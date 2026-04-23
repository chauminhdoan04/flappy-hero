import cv2
import mediapipe as mp
import pygame


class HandController:
    def __init__(self):
        self.cap = cv2.VideoCapture(0)

        self.mp_hands = mp.solutions.hands
        self.hands = self.mp_hands.Hands()

        self.mp_draw = mp.solutions.drawing_utils
        self.frame = None

    def get_frame(self):
        ret, frame = self.cap.read()
        if not ret:
            return None, "neutral", 0.5, 0.5

        frame = cv2.flip(frame, 1)

        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = self.hands.process(rgb)

        hand_y = 0.5
        gesture = "neutral"

        if results.multi_hand_landmarks:
            hand = results.multi_hand_landmarks[0]
            lm = hand.landmark

            index_tip = lm[8]
            hand_y = index_tip.y

            if hand_y < 0.4:
                gesture = "raise"
            elif hand_y > 0.6:
                gesture = "lower"

            self.mp_draw.draw_landmarks(
                frame, hand, self.mp_hands.HAND_CONNECTIONS
            )

        self.frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        return frame, gesture, 0, hand_y

    def get_pygame_surface(self):
        if self.frame is None:
            return None

        frame = cv2.flip(self.frame, 1)
        frame = cv2.rotate(frame, cv2.ROTATE_90_COUNTERCLOCKWISE)
        return pygame.surfarray.make_surface(frame)

    def release(self):
        self.cap.release()


def create_hand_controller():
    return HandController()