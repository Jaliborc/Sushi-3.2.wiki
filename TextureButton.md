TextureButton is a [button](http://wowprogramming.com/docs/widgets/Button) class which inherits from [ButtonBase](ButtonBase) and provides buttons with [texture](http://www.wowpedia.org/API_Texture_SetTexture) or [backdrop](http://www.wowpedia.org/Backdrop) backgrounds.

### Methods
|Name|Description|
|:--|:--|
| SetTexture (file)|Sets the texture file path (string) or backdrop (table) to be displayed by the widget.|
| GetTexture ()|Returns the texture file path or backdrop displayed by the widget.|

### Backdrop Tables
This class uses the same structure for backdrop tables as in the [standard definition](http://wowprogramming.com/docs/api_types#backdrop), but with the following extra members:

|Name|Description|
|:--|:--|
| bgColor|Optional table with 4 values representing the RGBA code for the color and alpha of the background. All values from 0 to 1.|
| edgeColor|Optional table with 4 values representing the RGBA code for the color and alpha of the border. All values from 0 to 1.|

### Example
    myButton = SushiIconCheck()
    myButton:SetIcon('Interface/Addons/MyAddon/NorrisPic.tga')
    myButton:SetLabel('Chuck Norris')
    
    myButton:SetCall('OnClick', function(myButton, checked)
    	if checked then
    		print("You cannot enable Chuck Norris, Chuck Norris never disables.")
    	else
    		print("You cannot disable Chuck Norris, Chuck Norris disables you.")
    	end
    end)