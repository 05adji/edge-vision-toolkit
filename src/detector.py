import cv2
import numpy as np


class MOG2Detector:
    def __init__(self, min_area=1500):
        self.bg_sub = cv2.createBackgroundSubtractorMOG2(
            history=500, varThreshold=50, detectShadows=False
        )
        self.min_area = min_area

    def detect(self, frame):
        mask = self.bg_sub.apply(frame)
        contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        boxes = []
        for cnt in contours:
            if cv2.contourArea(cnt) >= self.min_area:
                boxes.append(cv2.boundingRect(cnt))
        return boxes


class ONNXDetector:
    def __init__(self, model_path, conf_threshold=0.5, iou_threshold=0.45, target_classes=None):
        import onnxruntime as ort

        self.session = ort.InferenceSession(model_path, providers=["CPUExecutionProvider"])
        self.input_name = self.session.get_inputs()[0].name
        shape = self.session.get_inputs()[0].shape
        self.input_size = shape[2] if isinstance(shape[2], int) else 640
        self.conf_threshold = conf_threshold
        self.iou_threshold = iou_threshold

        out_shape = self.session.get_outputs()[0].shape
        self.num_classes = (
            out_shape[1] - 4
            if len(out_shape) == 3 and isinstance(out_shape[1], int) and out_shape[1] > 4
            else None
        )

        if target_classes is not None:
            target_classes = list(target_classes)
            if len(target_classes) == 0:
                raise ValueError(
                    "target_classes cannot be empty. Pass None to detect all classes."
                )
            if self.num_classes is not None:
                invalid = [c for c in target_classes if c < 0 or c >= self.num_classes]
                if invalid:
                    raise ValueError(
                        f"Invalid class ID(s) {invalid}. "
                        f"Expected values in range [0, {self.num_classes - 1}]."
                    )
        self.target_classes = target_classes

    def detect(self, frame):
        orig_h, orig_w = frame.shape[:2]

        blob = cv2.dnn.blobFromImage(
            frame, scalefactor=1 / 255.0,
            size=(self.input_size, self.input_size),
            swapRB=True, crop=False
        )
        outputs = self.session.run(None, {self.input_name: blob})[0]

        preds = np.squeeze(outputs).T
        scores = np.max(preds[:, 4:], axis=1)
        class_ids = np.argmax(preds[:, 4:], axis=1)
        mask = scores >= self.conf_threshold
        if self.target_classes is not None:
            mask &= np.isin(class_ids, self.target_classes)
        preds, scores = preds[mask], scores[mask]

        if len(preds) == 0:
            return []

        scale_x, scale_y = orig_w / self.input_size, orig_h / self.input_size
        raw_boxes = []
        for cx, cy, bw, bh in preds[:, :4]:
            x = int((cx - bw / 2) * scale_x)
            y = int((cy - bh / 2) * scale_y)
            raw_boxes.append([x, y, int(bw * scale_x), int(bh * scale_y)])

        indices = cv2.dnn.NMSBoxes(
            raw_boxes, scores.tolist(), self.conf_threshold, self.iou_threshold
        )
        if len(indices) == 0:
            return []
        return [tuple(raw_boxes[int(i)]) for i in np.array(indices).flatten()]