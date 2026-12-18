import sys
import types
from pathlib import Path

import pytest

# Allow pytest to import modules from src/ without packaging setup
SRC_DIR = Path(__file__).resolve().parents[1] / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from detector import ONNXDetector


class DummyTensor:
    def __init__(self, name, shape):
        self.name = name
        self.shape = shape


class DummySession:
    def __init__(self, model_path, providers=None, output_shape=None):
        self.model_path = model_path
        self.providers = providers
        self._output_shape = output_shape or [1, 84, 8400]

    def get_inputs(self):
        return [DummyTensor("images", [1, 3, 640, 640])]

    def get_outputs(self):
        return [DummyTensor("output0", self._output_shape)]


def _mock_onnxruntime(monkeypatch, output_shape=None):
    fake_ort = types.SimpleNamespace(
        InferenceSession=lambda model_path, providers=None: DummySession(
            model_path, providers=providers, output_shape=output_shape
        )
    )
    monkeypatch.setitem(sys.modules, "onnxruntime", fake_ort)


@pytest.mark.parametrize(
    "target_classes, expected",
    [
        (None, None),
        ([0], [0]),
        ([79], [79]),
        ([0, 39], [0, 39]),
        ({0, 2}, [0, 2]),
    ],
)
def test_valid_target_classes(monkeypatch, target_classes, expected):
    _mock_onnxruntime(monkeypatch)
    detector = ONNXDetector("dummy.onnx", target_classes=target_classes)

    assert detector.num_classes == 80
    if expected is None:
        assert detector.target_classes is None
    else:
        assert isinstance(detector.target_classes, list)
        assert sorted(detector.target_classes) == expected


@pytest.mark.parametrize("invalid_classes", [[-1], [80], [0, 999], [-5, 100]])
def test_out_of_range_class_ids_raise_value_error(monkeypatch, invalid_classes):
    _mock_onnxruntime(monkeypatch)

    with pytest.raises(ValueError, match="Invalid class ID"):
        ONNXDetector("dummy.onnx", target_classes=invalid_classes)


def test_empty_target_classes_raises_value_error(monkeypatch):
    _mock_onnxruntime(monkeypatch)

    with pytest.raises(ValueError, match="cannot be empty"):
        ONNXDetector("dummy.onnx", target_classes=[])


def test_dynamic_output_shape_skips_range_check(monkeypatch):
    _mock_onnxruntime(monkeypatch, output_shape=[1, "channels", 8400])
    detector = ONNXDetector("dummy.onnx", target_classes=[999])

    assert detector.num_classes is None
    assert detector.target_classes == [999]