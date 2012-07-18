CheckButton is a [checkbutton](http://wowprogramming.com/docs/widgets/CheckButton) class which inherits from the [ButtonBase](ButtonBase) class and _InterfaceOptionsCheckButtonTemplate_ standard template.

> ![Preview](https://github.com/jaliborc/Sushi-3.0/wiki/Images/CheckButton.png)

### Methods
|Name|Description|
|:--|:--|
| SetLabel (label)|Alias for "SetText".|
| GetLabel ()|Alias for "GetText".|
| SetSmall (small)|If set to true, the widget's label will be displayed with a smaller font than normal.|
| IsSmall ()|Returns whether the label is being displayed with a smaller font.|
| SetValue (checked)|Alias for "SetChecked".|
| GetValue ()|Alias for "GetChecked".|

### Calls
|Name|Description|
|:--|:--|
| OnClick (checked), OnInput (checked)|Fired on click. Passes whether the widget is checked.|
| OnUpdate|Fired on click, after the other calls.|

### Example
    myButton = SushiCheckButton()
    myButton:SetLabel('Salmon')
    myButton:SetSmall(true)
    
    myButton:SetCall('OnClick', function(myButton, checked)
    	if checked then
    		print("You can have small salmon.")
    	else
    		print("You cannot have small salmon.")
    	end
    end)