import librosa
from process_music import MinMaxNormaliser

class SoundGenerator:
    """ 
        SoundGenerator is responsible for generating audios from spectrograms
    """

    def __init__(self, vae, hop_length):
        self.vae = vae
        self.hop_length = hop_length
        self.min_max_normaliser = MinMaxNormaliser(0, 1) #range of numbers


    def generate(self, spectrograms, min_max_values):
        generated_spectrograms, _ = self.vae.reconstruct(spectrograms)
        signals = self.convert_spectrograms_to_audio(generated_spectrograms, min_max_values)
        return signals

    def convert_spectrograms_to_audio(self, generated_spectrograms, min_max_values):
        signals = []
        """
            Steps:
                1- Reshape log spectrograms (generated_spectrograms is log_spectrograms not spectrograms(linear_spectrograms))
                2- Apply denormalisation (by function denormalise in MinMaxNormaliser)
                3- Log spectrograms -> spectrograms from db to amplitude
                4- Apply Griffin-Lim for convert specrograms to signal (in librosa)
                5- Add signal to signals[]
        """
        for spectrogram, min_max_value in zip(generated_spectrograms, min_max_values):
            # Reshape log spectrograms (drop last index (channel))
            log_spectrogram = spectrogram[:, :, 0]
            #Apply denormalisation
            denorm_log_spectrogram = self.min_max_normaliser.denormalise(log_spectrogram, min_max_value["min"],  min_max_value["max"])
            #Log spectrograms -> spectrograms
            spec = librosa.db_to_amplitude(denorm_log_spectrogram)
            #Apply Griffin-Lim for convert specrograms to signal
            signal = librosa.istft(spec, hop_length=self.hop_length)

            signals.append(signal)

        return signals