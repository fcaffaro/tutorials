# GAN con TensorFlow: schema (febbraio 2021)

Schema a memoria di una DCGAN su MNIST: generatore e discriminatore, perdite, passo di addestramento con `tf.GradientTape`. È pseudocodice, non si esegue: ci sono nomi abbreviati e righe incomplete.

```python
(train, train), (test.,,) = datasets.load..

train_images.reshape(train_images[0], 28, 28,1)

train_dataset = tf.data.Datasets.from_tensor_slices(train_images).shuffle(buffer_size).batch(batch_size(


generator:
	dense 7*7*256, input=(100,0)
	reshape((7,7,256))
	conv2dtranspose(128, (5,5), strides=(1,1)	7*7*128
	conv2dtranspose(64, (5,5), strides=(2,2)	14*14*64
	conv2dtranspose(1, (5,5), strides=(2,2)		28*28*1
		activation='tanh'

discriminator:
	conv2d(64, (5,5), strides=(2, 2), input = (28,28,1)	14*14*64
	conv2d(128, (5,5), stride=(2,2)				7*7*128
	flatten()
	dense(1)
	

#define loss
cross_entropy = keras.losses.BinaryCrossentropy()

def d_loss(real_output, fake_output):
	real_loss = cross_entropy(tf.ones_like(real_ouput), real...
	fake_loss = ...
	total_loss = real_loss + fake_loss


#define optimizers


#inner train loop
	-generate noise
	with tf.GradientTape() as g_tape, ...:
		generate images
		
		real_ouput = discriminator(images)
		fake_ouptu = discriminator(generated_images)

		gen_loss = ...
		disc_loss = ..

	g_grad = gen_tape.gradient(gen_loss, generator.trainable_variables)
	g_grad = gen_tape.gradient(gen_loss, generator.trainable_variables)

	generator.optimizer.apply_gradients(zipe(g_grad, gen.trainable

#outer train
for epoch in epoch:
	for image_batch in dataset:
		train_step(image_batch)

	

```
