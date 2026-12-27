# Appunti sulla serie PyTorch di sentdex (novembre 2020)

```text
shuffle?
	- because otherwise for the network are all 0 then all 1 then ...

balance?
	- because otherwise focus on more present (the wuickest way to decrease loss is predict well 3 and then it stuck)

Why batch dataset?
	- memory problems
	- more ability to generalize, since it optimize a batch at time



define network class:

	1. Net class that inerith nn.Module (include super().__init__()
		- define layers architecture
	2. defin forward function (define flow)
		- data x
		- x = self.fc1(x) define how x pass through the network
		- add activation function F.relu


define dataset class:
	
	1. Consider that images have diff size -> define img_size standard for all
		- resize to img_size the max dimension. Not keep ratio but extend min dimension padding with 0
		- more complex operations may inclued cropping, etc
	2. is color a relevant features? otherwise grayscale

Memory errors:
	- decrease batch size


Tune model:
	1. How to evaluate:
		- during training you can see loss but you should also granular testinf
		- during training you should compare how the model behave on train sample and test sample to learn how it
			o 99% of the time you can deal with the problem analyzing in-sample accuracy in-sample loss, out-sample accuracy and out-sample loss
			o with these measures you can infere when stop the learning and compare different models
```
