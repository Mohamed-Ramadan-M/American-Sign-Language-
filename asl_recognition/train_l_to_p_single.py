import os
import numpy as np
import cv2
import mediapipe as mp
from tqdm import tqdm
from models.l_to_p_classifier import ASLLtoPClassifier

def extract_landmarks(image_path, hands):
    image = cv2.imread(image_path)
    if image is None:
        return None
    image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
    results = hands.process(image_rgb)
    if results.multi_hand_landmarks:
        landmarks = results.multi_hand_landmarks[0]
        landmarks_array = np.zeros((21, 3))
        for i, landmark in enumerate(landmarks.landmark):
            landmarks_array[i] = [landmark.x, landmark.y, landmark.z]
        return landmarks_array
    return None

def normalize_landmarks(landmarks):
    if landmarks is None:
        return None
    wrist = landmarks[0]
    centered = landmarks - wrist
    scale = np.linalg.norm(centered[9])
    if scale > 0:
        normalized = centered / scale
    else:
        normalized = centered
    return normalized.flatten()

def main():
    mp_hands = mp.solutions.hands
    hands = mp_hands.Hands(
        static_image_mode=True,
        max_num_hands=1,
        min_detection_confidence=0.5
    )
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    train_dir = os.path.join(base_dir, "asl_dataset", "asl_alphabet_train", "asl_alphabet_train")
    output_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")
    os.makedirs(output_dir, exist_ok=True)
    target_letters = ['L', 'M', 'N', 'O', 'P']
    print(f"Training L-to-P ASL recognition model")
    print(f"Train directory: {train_dir}")
    print(f"Output directory: {output_dir}")
    if not os.path.exists(train_dir):
        print(f"Error: Training directory not found: {train_dir}")
        return
    all_landmarks = []
    all_labels = []
    label_mapping = {i: letter for i, letter in enumerate(target_letters)}
    for i, letter in enumerate(target_letters):
        letter_dir = os.path.join(train_dir, letter)
        if not os.path.exists(letter_dir):
            print(f"Warning: Directory for letter {letter} not found: {letter_dir}")
            continue
        print(f"Processing letter {letter} from {letter_dir}")
        image_files = [f for f in os.listdir(letter_dir) if f.lower().endswith(('.png', '.jpg', '.jpeg'))]
        print(f"Found {len(image_files)} images for letter {letter}")
        landmarks_list = []
        success_count = 0
        fail_count = 0
        print(f"Extracting landmarks for letter {letter}...")
        for img_file in tqdm(image_files):
            img_path = os.path.join(letter_dir, img_file)
            try:
                landmarks = extract_landmarks(img_path, hands)
                if landmarks is not None:
                    normalized = normalize_landmarks(landmarks)
                    if normalized is not None:
                        landmarks_list.append(normalized)
                        success_count += 1
                    else:
                        fail_count += 1
                else:
                    fail_count += 1
            except Exception as e:
                print(f"Error processing image {img_path}: {str(e)}")
                fail_count += 1
        print(f"Processed {success_count + fail_count} images for letter {letter}")
        print(f"Successfully extracted landmarks: {success_count}")
        print(f"Failed to extract landmarks: {fail_count}")
        if landmarks_list:
            letter_data = np.array(landmarks_list)
            letter_labels = np.full(len(landmarks_list), i)
            all_landmarks.append(letter_data)
            all_labels.append(letter_labels)
            letter_data_path = os.path.join(output_dir, f"{letter}_landmarks.npz")
            np.savez(letter_data_path, 
                    X=letter_data, 
                    y=letter_labels,
                    letter=letter)
            print(f"Saved {len(letter_data)} samples for letter {letter} to {letter_data_path}")
    if all_landmarks:
        X_combined = np.vstack(all_landmarks)
        y_combined = np.concatenate(all_labels)
        l_to_p_data_path = os.path.join(output_dir, 'l_to_p_landmarks.npz')
        np.savez(l_to_p_data_path, 
                X=X_combined, 
                y=y_combined, 
                label_mapping=label_mapping)
        print(f"Created combined dataset with {len(X_combined)} samples")
        print("Training the L-to-P classifier...")
        classifier = ASLLtoPClassifier()
        classifier.train(X_combined, y_combined, 
                        label_mapping=label_mapping, 
                        tune_hyperparams=False)
        model_path = os.path.join(output_dir, 'asl_l_to_p_model.pkl')
        classifier.save(model_path)
        print("Training complete!")
        print(f"Model saved to {model_path}")
    else:
        print("No data could be processed. Check that the directories exist and contain images.")

if __name__ == "__main__":
    main() 