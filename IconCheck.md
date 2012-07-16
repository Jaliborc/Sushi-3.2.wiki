IconCheck is a class which inherits from [CheckButton](CheckButton) and provides [checkbuttons](http://wowprogramming.com/docs/widgets/CheckButton) with illustrative icons.

### Methods
|Name|Description|
|:--|:--|
| SetIcon (icon)|Sets the texture file to be displayed by the widget.|
| GetIcon ()|Returns the current texture file being displayed by the widget.|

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