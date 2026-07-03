""" THIS FILE FOR VAE AND TRAIN MODEL"""
from tensorflow import keras
import numpy as np
import os
import pickle
import matplotlib.pyplot as plt
import tensorflow as tf

#CONSTANTS
LEARNING_RATE = 0.0005
BATCH_SIZE = 64
EPOCHS = 150

class VAE(keras.Model):
    """
        need width, height, channel to read spectrograms
        conv_filters: number of filters for each layers
        conv_kernels: kernel size for each layers size of filters in image can be 2 * 2 ..
                                                                                        ..
        strides same thing - strides refer to the step size with which the convolutional filter
        latent_space_dim: for dimension of bottlenick
    """
    def __init__(self, input_shape, conv_filters, conv_kernels, conv_strides, latent_space_dim):
        super(VAE, self).__init__()
        self._input_shape = input_shape # width, height, number of channel like [28, 28, 1] 28 , 28, one channel
        self.conv_filters = conv_filters # list or tuble ex [2, 4, 8] first layer 2 filters, second 4 filters, third 8 filters
        self.conv_kernels = conv_kernels # list or tuble ex [3, 5, 3] first layer 3 * 3 size of filter and so on
        self.conv_strides = conv_strides # list or tuble ex [1, 2, 2] step of the first filter 1 second filter 2 
        self.latent_space_dim = latent_space_dim # integer like 2 mean 2 dimension
        self.encoder = None  # like tensorflow model keras model
        self.decoder = None
        self.model = None
        self.num_conv_layers = len(conv_filters)
        self.shape_before_flatten = None
        self.reconstruction_loss_weight = 1000000
        self.mu = None
        self.log_variance = None
        
        self.build()
    
    def build(self):
        self.build_encoder()
        self.build_decoder()
        self.build_autoencoder()

    def build_encoder(self):
        encoder_input = self.add_encoder_input()
        conv_layers = self.add_conv_layers(encoder_input) #Build Convloution layers
        encoder_output = self.bottleneck(conv_layers)  #Output of conv_layers go to the bottleneck
        self.encoder = keras.Model(encoder_input, encoder_output, name="encoder") 

    def add_encoder_input(self):
        return keras.layers.Input(shape=self._input_shape, name="encoder_input")

    def add_conv_layers(self, encoder_input):
        """ create all conv blocks in encoder"""
        x = encoder_input
        for layer in range(self.num_conv_layers):
            x = self.add_conv_layer(layer, x)
        return x
        
    def add_conv_layer(self, layer, x):
        conv_layer = keras.layers.Conv2D(
            filters=self.conv_filters[layer],
            kernel_size = self.conv_kernels[layer],
            strides = self.conv_strides[layer],
            padding = "same",
            name = f"conv_layer{layer + 1}"
        )
        x = conv_layer(x)
        x = keras.layers.ReLU()(x)
        x = keras.layers.BatchNormalization()(x)
        return x

    def sampling(self, args):
        mu, log_variance = args
        epsilon = tf.random.normal(shape=tf.shape(mu))
        return mu + tf.exp(0.5 * log_variance) * epsilon

    def bottleneck(self, conv_layers):
        """ Flatten data and add bottleneck with the gussian sampling  (Dense layer)"""
        self.shape_before_flatten = keras.backend.int_shape(conv_layers)[1:] #[2(batch size), 7(width), 7(height), 32(number of channel)]we not need batch size as shape
        x = keras.layers.Flatten()(conv_layers)
        self.mu = keras.layers.Dense(self.latent_space_dim, name="mean")(x)
        self.log_variance = keras.layers.Dense(self.latent_space_dim, name="log_variance")(x)

        def sample_point_from_normal_distribution(args):
            mu, log_variance = args
            epsilon = tf.keras.backend.random_normal(shape=tf.shape(mu), mean=0., stddev=1.0)
            return mu + tf.exp(log_variance / 2) * epsilon
                    
        x = keras.layers.Lambda(sample_point_from_normal_distribution, output_shape=(self.latent_space_dim,), name="encoder_output")([self.mu, self.log_variance])
        return x
                    ###    DECODER    ###
    

    def build_decoder(self):
        decoder_input = self.add_decoder_input()
        dense_layer = self.add_dense_layer(decoder_input)
        reshape_layer = self.add_reshape_layer(dense_layer)
        conv_transpose_layers = self.add_conv_transpose_layers(reshape_layer)
        decoder_output = self.add_decoder_output(conv_transpose_layers)
        self.decoder = keras.Model(decoder_input, decoder_output, name="decoder")

    def add_decoder_input(self):
        return keras.layers.Input(shape=(self.latent_space_dim,), name="decoder_input")

    def add_dense_layer(self, decoder_input):
        number_of_neurons = np.prod(self.shape_before_flatten) # convert from[1, 2, 4] to 1 * 2 * 4 = 8
        return keras.layers.Dense(number_of_neurons, name="decoder_dense")(decoder_input)

    def add_reshape_layer(self, dense_layer):
        return keras.layers.Reshape(self.shape_before_flatten)(dense_layer)

    def add_conv_transpose_layers(self, reshape_layer):
        """
        Add conv transpose layers
        loop through all conv layers in reverse order and stop at the first layer
        1
            2                            2
        1      3                    3
            2       in reverse           2  STOP AT THE FIRST LAYER
        1      3                    3     
            2                            2
        1
        """
        x = reshape_layer
        for layer in reversed(range(1, self.num_conv_layers)):
            x = self.add_conv_transpose_layer(layer, x)
        return x
        
    def add_conv_transpose_layer(self, layer, x):
        conv_transpose_layer = keras.layers.Conv2DTranspose(
            filters=self.conv_filters[layer],
            kernel_size=self.conv_kernels[layer],
            strides=self.conv_strides[layer],
            padding="same",
            name=f"conv_transpose_layer{self.num_conv_layers - layer}"
        )
        x = conv_transpose_layer(x)
        x = keras.layers.ReLU()(x)
        x = keras.layers.BatchNormalization()(x)
        return x

    def add_decoder_output(self, x):
        conv_transpose_layer = keras.layers.Conv2DTranspose(
                filters=1,
                kernel_size=self.conv_kernels[0],
                strides=self.conv_strides[0],
                padding="same",
                name=f"conv_transpose_layer{self.num_conv_layers}"
            )
        x = conv_transpose_layer(x)
        return keras.layers.Activation("sigmoid", name="sigmoid_layer")(x)

                ###   AUTOENCODER  ###

    def build_autoencoder(self):
        model_input = self.add_encoder_input()
        model_output = self.decoder(self.encoder(model_input))
        self.model = keras.Model(model_input, model_output, name="autoencoder")

    def compile(self, learning_rate=0.0001):
        optimizer = keras.optimizers.Adam(learning_rate=learning_rate)
        self.model.compile(optimizer=optimizer, loss=self.calc_combined_loss,
                           metrics = [self.reconstruction_loss, self.calc_kl_loss])

    def call(self, inputs):
        mu, log_variance, z = self.encoder(inputs)
        reconstructed = self.decoder(z)
        return reconstructed
    
    def calc_combined_loss(self, y_target, y_predicted):
        #combined_loss
        return self.reconstruction_loss_weight * self.reconstruction_loss(y_target, y_predicted) + self.calc_kl_loss(y_target, y_predicted)

    def reconstruction_loss(self, y_target, y_predicted):
        error = y_target - y_predicted
        return tf.reduce_mean(tf.square(error), axis=[1, 2, 3]) # reconstraction_error

    def calc_kl_loss(self, y_target, y_predicted):
        kl_loss = -0.5 * tf.reduce_sum(1 + y_predicted - tf.square(y_target) -
                            tf.exp(y_predicted), axis=1)
        return kl_loss

    def train(self, x_train, batch_size, num_epochs):
        self.model.fit(x_train, x_train, batch_size=batch_size, epochs=num_epochs, shuffle=True) #shuffle->train خلط البيانات قبل ال

    # def train_step(self, data):
    #     with tf.GradientTape() as tape:
    #         mu, log_variance, z = self.encoder(data)
    #         reconstructed = self.decoder(z)
    #         reconstruction_loss = self.reconstruction_loss(data, reconstructed)
    #         kl_loss = self.calc_kl_loss(mu, log_variance)
    #         total_loss = self.reconstruction_loss_weight * reconstruction_loss + kl_loss

    #     grads = tape.gradient(total_loss, self.trainable_weights)
    #     self.optimizer.apply_gradients(zip(grads, self.trainable_weights))
    #     return {
    #         "loss": total_loss,
    #         "reconstruction_loss": reconstruction_loss,
    #         "kl_loss": kl_loss,
    #     }
    
    def summary(self):
        self.encoder.summary()
        self.decoder.summary()
        self.model.summary()

    def reconstruct(self, images):
        latent_representation = self.encoder.predict(images)
        reconstructed_images = self.decoder.predict(latent_representation)
        return reconstructed_images, latent_representation
        
    def save(self, save_folder="."):
        self.create_folder_if_doesnot_exist(save_folder)
        self.save_parameters(save_folder)
        self.save_weights(save_folder)
        
    def create_folder_if_doesnot_exist(self, folder):
        if not os.path.exists(folder):
            os.makedirs(folder)
            
    def save_parameters(self, folder):
        parameters = [
            self._input_shape,
            self.conv_filters,
            self.conv_kernels,
            self.conv_strides,
            self.latent_space_dim
        ]
        save_path = os.path.join(folder,"parameters.pkl")
        with open(save_path, "wb") as file:
            pickle.dump(parameters, file)


    def save_weights(self, folder):
        save_path = os.path.join(folder,"weights.weights.h5")
        self.model.save_weights(save_path)
        
    
    @classmethod
    def load(cls, save_folder):
        parameters_path = os.path.join(save_folder, "parameters.pkl")
        with open(parameters_path, "rb") as file:
            parameters = pickle.load(file)
        autoencoder = VAE(*parameters)
        weights_path = os.path.join(save_folder, "weights.weights.h5")
        autoencoder.load_weights(weights_path)
        return autoencoder
        
    def load_weights(self, weights_path):
        self.model.load_weights(weights_path)

# # for KnowAE only
# def select_images(images, labels, num_images=10):
#     sample_images_index = np.random.choice(range(len(images)), num_images)
#     sample_images = images[sample_images_index]
#     sample_labels = labels[sample_images_index]
#     return sample_images, sample_labels


# def plot_reconstructed_images(images, reconstructed_images):
#     fig = plt.figure(figsize=(15, 3))
#     num_images = len(images)
#     for i, (image, reconstructed_image) in enumerate(zip(images, reconstructed_images)):
#         image = image.squeeze()
#         ax = fig.add_subplot(2, num_images, i + 1)
#         ax.axis("off")
#         ax.imshow(image, cmap="gray_r")
#         reconstructed_image = reconstructed_image.squeeze()
#         ax = fig.add_subplot(2, num_images, i + num_images + 1)
#         ax.axis("off")
#         ax.imshow(reconstructed_image, cmap="gray_r")
#     plt.show()


# def plot_images_encoded_in_latent_space(latent_representations, sample_labels):
#     plt.figure(figsize=(10, 10))
#     plt.scatter(latent_representations[:, 0],
#                 latent_representations[:, 1],
#                 cmap="rainbow",
#                 c=sample_labels,
#                 alpha=0.5,
#                 s=2)
#     plt.colorbar()
#     plt.show()





def load_spectograms(spectograms_path):
    x_train = []
    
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

    x_train = np.array(x_train)
    x_train = x_train[..., np.newaxis] # [3000(n_of_samples), (256)n_bins, 64(n_frames), 1(np.newaxis)] 1 because we deal with gray scale
    return x_train


# Usage example
if __name__ == "__main__":
    
    SPECTOGRAM_PATH = "D:/Summer_training_FEHU_1st_CSE/WEB/Final_project/fsdd/spectograms"    
    x_train = load_spectograms(SPECTOGRAM_PATH)

    # autoencoder = VAE(
    #     input_shape=(256, 64, 1),
    #     conv_filters=(512, 256, 128, 64, 32),
    #     conv_kernels=(3, 3, 3, 3, 3),
    #     conv_strides=(2, 2, 2, 2, (2, 1)),
    #     latent_space_dim=128
    # )
    # autoencoder.summary()
    # autoencoder.compile(LEARNING_RATE)
    # try:
    #     autoencoder.train(x_train, BATCH_SIZE, EPOCHS)
    # except Exception as e:
    #     print(f"An error occurred during training: {str(e)}")

    # autoencoder.save("sound_generate_model")
    autoencoder2 = VAE.load("sound_generate_model")
    autoencoder2.summary()

    # num_sample_images_to_show = 8
    # sample_images, _ = select_images(x_test, y_test, num_sample_images_to_show)
    # reconstructed_images, _ = autoencoder2.reconstruct(sample_images)
    # plot_reconstructed_images(sample_images, reconstructed_images)

    # num_images = 6000
    # sample_images, sample_labels = select_images(x_test, y_test, num_images)
    # _, latent_representations = autoencoder2.reconstruct(sample_images)
    # plot_images_encoded_in_latent_space(latent_representations, sample_labels)