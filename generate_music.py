import soundfile as sf
import numpy as np
import os
import pickle
from autoencoder import VAE
from sound_generator import SoundGenerator

HOP_LENGTH = 256
SAVE_DIR_ORIGINAL = "D:/Summer_training_FEHU_1st_CSE/WEB/Final_project/static/samples/original"
SAVE_DIR_GENERATED = "D:/Summer_training_FEHU_1st_CSE/WEB/Final_project/static/samples/generated"
MIN_MAX_VALUES_PATH = "D:/Summer_training_FEHU_1st_CSE/WEB/Final_project/fsdd/min_max_values.pkl"
SPECTOGRAM_PATH = "D:/Summer_training_FEHU_1st_CSE/WEB/Final_project/fsdd/spectograms/"

def number_buttton(number):
    match number:
        case 0:
            return 0, 300
        case 1:
            return 301, 600
        case 2:
            return 601, 900
        case 3:
            return 901, 1200
        case 4:
            return 1201, 1500
        case 5:
            return 1501, 1800
        case 6:
            return 1801, 2100
        case 7:
            return 2101, 2400
        case 8:
            return 2401, 2700
        case 9:
            return 2701, 3000


def load_spectograms(spectograms_path):
    x_train = []
    file_paths = []
    
    for root, _, file_names in os.walk(spectograms_path):
        for file_name in file_names:
            file_path = os.path.join(root, file_name)
            spectograms = np.load(file_path)#shape ==> (n_bins, n_frames) i need (n_bins, n_frames, 1) because CNN need 3D 
            target_frames = 64  # assuming 64 is the desired number of frames
            if spectograms.shape[1] < target_frames:
                # Pad with zeros if frames are less than target_frames
                padding = target_frames - spectograms.shape[1]
                spectograms = np.pad(spectograms, ((0, 0), (0, padding)), mode='constant')
            elif spectograms.shape[1] > target_frames:
                # Truncate if frames are more than target_frames
                spectograms = spectograms[:, :target_frames]
            x_train.append(spectograms)
            file_paths.append(file_path)

    x_train = np.array(x_train)
    x_train = x_train[..., np.newaxis] # [3000(n_of_samples), (256)n_bins, 64(n_frames), 1(np.newaxis)] 1 because we deal with gray scale
    return x_train, file_paths

def select_spectrograms(spectrograms, file_paths, min_max_values, num=None):
    sampled_indexes = [np.random.randint(number_buttton(num)[0], number_buttton(num)[1])]
    print("Sampled", sampled_indexes)
    print("nnnnnn")
    sampled_spectrogrmas = spectrograms[sampled_indexes]
    file_paths = [file_paths[index] for index in sampled_indexes]
    sampled_min_max_values = [min_max_values[file_path] for file_path in file_paths]
    return sampled_spectrogrmas, sampled_min_max_values


def save_signals(signals, save_dir, sample_rate=22050):
    for i, signal in enumerate(signals):
        amplified_signal = signal * 200
        amplified_signal = np.clip(amplified_signal, -32768, 32767)
        save_path = os.path.join(save_dir, str(i) + ".wav")
        sf.write(save_path, amplified_signal, sample_rate)


def generate_digits(number):
    # initialise sound generator
    vae = VAE.load("sound_generate_model")
    sound_generator = SoundGenerator(vae, HOP_LENGTH)

    # load spectrograms + min max values
    with open(MIN_MAX_VALUES_PATH, "rb") as file:
        min_max_values = pickle.load(file)


    spectrograms, file_paths = load_spectograms(SPECTOGRAM_PATH)

    # sample spectrograms + min max values
    sample_specs, sample_min_max_values = select_spectrograms(spectrograms, file_paths, min_max_values, num = number)

    # generate audio for sampled spectrograms
    signals = sound_generator.generate(sample_specs, sample_min_max_values)

    # convert spectrogram samples to audio
    original_signals = sound_generator.convert_spectrograms_to_audio(sample_specs, sample_min_max_values)

    # save audio signals
    save_signals(signals, SAVE_DIR_GENERATED)
    save_signals(original_signals, SAVE_DIR_ORIGINAL)

def generate_music_(text):
    if text == "Digits":
        return "Enter on any digit on keyboard"