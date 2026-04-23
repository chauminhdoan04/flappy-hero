import cv2
import mediapipe as mp
import pygame
import numpy as np


class HandController:
    def __init__(self):
        try:
            self.cap = cv2.VideoCapture(0)
            if not self.cap.isOpened():
                print("⚠️ Camera not available")
                self.cap = None

            self.mp_hands = mp.solutions.hands
            self.hands = self.mp_hands.Hands()

            self.mp_draw = mp.solutions.drawing_utils
            self.frame = None
        except Exception as e:
            print(f"❌ HandController init error: {e}")
            self.cap = None
            self.hands = None

    def get_frame(self):
        if self.cap is None or self.hands is None:
            return None, "neutral", 0.5, 0.5

        try:
            ret, frame = self.cap.read()
            if not ret:
                return None, "neutral", 0.5, 0.5

            # Flip 1 lần duy nhất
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

            # Lưu frame RGB chuẩn cho pygame
            self.frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

            return self.frame, gesture, 0.5, hand_y

        except Exception as e:
            print(f"❌ get_frame error: {e}")
            return None, "neutral", 0.5, 0.5

    def get_pygame_surface(self):
        if self.frame is None:
            return None

        try:
            frame = self.frame.copy()

            # ⚠️ CHỈ transpose, KHÔNG rotate, KHÔNG flip thêm
            frame = np.transpose(frame, (1, 0, 2))

            surface = pygame.surfarray.make_surface(frame)
            return surface

        except Exception as e:
            print(f"❌ get_pygame_surface error: {e}")
            return None

    def release(self):
        if self.cap is not None:
            self.cap.release()
        if self.hands is not None:
            self.hands.close()


def create_hand_controller():
    try:
        return HandController()
    except Exception as e:
        print(f"❌ Failed to create HandController: {e}")
        return None