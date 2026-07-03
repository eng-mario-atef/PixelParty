import librosa
import numpy as np
import os
import pickle

#CONSTANTS
FRAME_SIZE = 512
HOP_LENGTH = 256
DURATION = 0.74 # in seconds
SAMPLE_RATE = 22050
MONO = True

"""
1- load a file
2- pad the signal (if necessary)
3- extracting log spectrogram from signal
4- normalise spectrogram
5- save the normalised spectrogram

PreprocessingPipeline
"""
class Loader:
    "Loader responsible to load audio file"
    def __init__(self, sample_rate, duration, mono):
        self.sample_rate = sample_rate
        self.duration = duration
        self.mono = mono

    def load(self, file_path):
        return librosa.load(file_path, sr=self.sample_rate, duration=self.duration, mono=self.mono)[0] # signal
        # this line return tuble has [0] -> signal , [1] -> sample rate so,  we need [0] only

class Padder:
    """ Padder is responsible to apply padding to an array """
    def __init__(self, mode="constant"):
        self.mode = mode

    """
        array [1, 2, 3] --> 2 ->[0, 0, 1, 2, 3] left pad 
        array [1, 2, 3] --> 2 ->[1, 2, 3, 0, 0] right pad (use that)
        and mode constant mean const number can use min value or max value from array 
    """
    def left_pad(self, array, num_of_missing_items):
        return np.pad(array, (num_of_missing_items, 0), mode=self.mode)

    def right_pad(self, array, num_of_missing_items):
        return np.pad(array, (0, num_of_missing_items), mode=self.mode)

class LogSpectrogramExtractor:
    """ LogSpectrogramExtractor extract log spectrograms in (dB) FROM time-series signal """
    def __init__(self, frame_size, hop_length):
        self.frame_size = frame_size
        self.hop_length = hop_length
    """                                                           UNDERSTAND THIS CLASS                               """ 
    def extract(self, signal):
        stft = librosa.stft(signal, n_fft = self.frame_size, hop_length=self.hop_length)[:-1] # return tuble(element,) but [0] return element not tuble
        #(1 + frame_size / 2, num_frames) ==> frame_size = 1024 -> 1024 / 2 + 1 = 513
        spectogram = np.abs(stft)
        return librosa.amplitude_to_db(spectogram) #log_spectogram
        
class MinMaxNormaliser:
    """ MinMaxNormaliser applies min and max normalisation to an array """
    def __init__(self, min_value, max_value):
        self.min_value = min_value
        self.max_value = max_value

    def normalise(self, array):
        norm_array = (array - array.min()) / (array.max() - array.min()) # normalise in range [0, 1]
        return norm_array * (self.max_value - self.min_value) + self.min_value # normalise in specific range of [min_value, max_value]

    def denormalise(self, norm_array, original_min, original_max):
        array = (norm_array - self.min_value) / (self.max_value - self.min_value) 
        return array * (original_max - original_min) + original_min


class Saver:
    """ Saver is responsible for save features, min & max values """
    def __init__(self, feature_save_dir, save_min_max_dir):
        self.feature_save_dir = feature_save_dir
        self.save_min_max_dir = save_min_max_dir

    def save_feature(self, feature, file_path):
        save_path = self.generate_save_path(file_path)
        np.save(save_path, feature)
        return save_path
        
    def generate_save_path(self, file_path):
        file_name = os.path.split(file_path)[1]
        return os.path.join(self.feature_save_dir, file_name + ".npy")

    def save_min_max(self, min_max_values):
        save_path = os.path.join(self.save_min_max_dir, "min_max_values.pkl")

        with open(save_path, "wb") as file:
            pickle.dump(min_max_values, file)


            
class PreprocessingPipeline:
    """ 
        PreprocessingPipeline processes audio files in a directory, applying the following steps to each file
        1- load a file
        2- pad the signal (if necessary)
        3- extracting log spectrogram from signal
        4- normalise spectrogram
        5- save the normalised spectrogram

        Storing the min max values for the all log spectogram
    """

    def __init__(self):
        self._loader = None
        self.padder = None
        self.extractor = None
        self.normaliser = None
        self.saver = None
        self.num_expected_samples = None
        self.min_max_values = {}

    @property
    def loader(self):
        return self._loader
    @loader.setter
    def loader(self, loader):
        self._loader = loader
        self.num_expected_samples = int(loader.sample_rate * loader.duration)
    
        

    def process(self, audio_files_dir):
        for root, _, files in os.walk(audio_files_dir):
            for file in files:
                file_path = os.path.join(root, file)
                self.process_file(file_path)
                print(f"Processed file {file_path}")
        self.saver.save_min_max(self.min_max_values)

    def process_file(self, file_path):
        signal = self.loader.load(file_path) #load file
        if self.is_padding(signal):
            signal = self.apply_padding(signal) #apply padding
            
        feature = self.extractor.extract(signal) # extraxt spectogram 
        norm_feature = self.normaliser.normalise(feature)
        save_path = self.saver.save_feature(norm_feature, file_path)
        self.save_min_max_val(save_path, feature.min(), feature.max())

    def is_padding(self, signal):
        if len(signal) < self.num_expected_samples:
            return True
        return False

    def apply_padding(self, signal):
        num_missing_values = self.num_expected_samples - len(signal)
        return self.padder.right_pad(signal, self.num_expected_samples) # padded signal 

    def save_min_max_val(self, save_path, min_val, max_val):
        self.min_max_values[save_path] = {
            "min":min_val,
            "max":max_val
        }

if __name__ == "__main__":
    SPECTROGRAMS_SAVE_DIR = "D:/Summer_training_FEHU_1st_CSE/WEB/Final_project/fsdd/spectograms/"
    MIN_MAX_VALUES_SAVE_DIR = "D:/Summer_training_FEHU_1st_CSE/WEB/Final_project/fsdd/"
    FILES_DIR = "D:/Summer_training_FEHU_1st_CSE/WEB/Final_project/recordings/"

    preprocessing_pipeline = PreprocessingPipeline()
    preprocessing_pipeline.loader = Loader(SAMPLE_RATE, DURATION, MONO)
    preprocessing_pipeline.padder = Padder()
    preprocessing_pipeline.extractor = LogSpectrogramExtractor(FRAME_SIZE, HOP_LENGTH)
    preprocessing_pipeline.normaliser = MinMaxNormaliser(0, 1)
    preprocessing_pipeline.saver = Saver(SPECTROGRAMS_SAVE_DIR, MIN_MAX_VALUES_SAVE_DIR)

    preprocessing_pipeline.process(FILES_DIR)