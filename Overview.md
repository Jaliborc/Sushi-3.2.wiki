Sushi is a GUI framework for the game _World of Warcraft_, designed to be:

* Versatile and easily extendable.
* Completely object oriented.
* Similar to Blizzard's frame API.

## What's in the Box?
Basically, Sushi is composed of a collection of frame classes, mostly designed with configuration menus in mind. Here is the complete list as of January 2012:

> ![Tasty!](https://github.com/jaliborc/Sushi-3.0/wiki/Sushi-Graph.png)

_Sushi requires Poncho-1.0 for generating the classes._

## How to use?
For instance, imagine you wish to create a `Dropdown`. After properly including Sushi in your addon _(see below)_, simply call the `SushiDropdown` class:

	local myDropdown = SushiDropdown()
	myDropdown:SetPoint('CENTER')
	myDropdown:SetLabel('My Awesome Dropdown')
	
	myDropdown:AddLine('Salmon')
	myDropdown:AddLine('Grouper')
	myDropdown:AddLine('None')
	
	myDropdown:SetCall('OnInput', function(self, v)
		if v == 'None' then
			print('Not hungry?')
		else
			print('You cannot have it.')
		end
	end)
	
Notice three facts:

* All classes are named as in the graph above, but preceded by `Sushi`.
* All functionality is available as methods, never as attributes.
* `Calls` work exactly alike the native `Scripts`, except they are custom for each class.

## How to install?
Sushi is installed exactly has any other library for World of Warcraft:

1. Download Sushi, [Poncho](https://github.com/Jaliborc/Poncho-1.0) and [LibStub](https://github.com/p3lim/LibStub).
2. Include the three folders in the directory of your add-on.
3. Add these three lines to your _.toc_ file, before any other loading line:

.

	LibStub\LibStub.lua
	Poncho-1.0\Poncho-1.0.xml
	Sushi-3.0\Sushi-3.0.xml
	
## Best practices.
After fully developing your project, it's advised to not include the classes which it does not require. Shall measure will improve loading time and reduce memory usage. For that purpose:

1. Inside the directory of your add-on, navigate to `Sushi -> Classes`.
2. On that particular folder, you will find a _.lua_ file for each class.
3. Remove the unnecessary ones.