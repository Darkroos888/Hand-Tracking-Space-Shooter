import cv2
import mediapipe as mp

class HandMapper:
    def __init__(self, mode=False, max_hands=2, detection_conf=0.5, track_conf=0.5):
        """
        Initializes MediaPipe hand tracker configuration.
        
        :param mode: bool, whether to use static image mode (False for dynamic detection).
        :param max_hands: int, maximum number of hands to detect.
        :param detection_conf: float, minimum confidence for initial detection.
        :param track_conf: float, minimum confidence for tracking.
        """
        self.mode = mode
        self.max_hands = max_hands
        self.detection_conf = detection_conf
        self.track_conf = track_conf

        # Initialize MediaPipe solutions
        self.mp_hands = mp.solutions.hands
        self.hands = self.mp_hands.Hands(
            static_image_mode=self.mode,
            max_num_hands=self.max_hands,
            min_detection_confidence=self.detection_conf,
            min_tracking_confidence=self.track_conf,
        )
        self.mp_draw = mp.solutions.drawing_utils

    def process_frame(self, frame):
        """
        Processes a frame and detects hand landmarks.
        
        :param frame: numpy.array, image in BGR format.
        :return: tuple, (drawn image, list of landmarks).
        """
        # Convert frame to RGB for MediaPipe
        img_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = self.hands.process(img_rgb)
        landmarks = []

        if results.multi_hand_landmarks:
            for hand_landmarks in results.multi_hand_landmarks:
                self.mp_draw.draw_landmarks(
                    frame, hand_landmarks, self.mp_hands.HAND_CONNECTIONS
                )
                # Extract keypoint coordinates
                for id, lm in enumerate(hand_landmarks.landmark):
                    h, w, _ = frame.shape
                    landmarks.append((id, lm.x, lm.y))
        return frame, landmarks

    def close(self):
        """Releases MediaPipe resources."""
        self.hands.close()