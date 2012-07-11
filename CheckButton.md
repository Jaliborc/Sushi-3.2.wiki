CheckButton is a simple class which inherits from the [ButtonBase](ButtonBase) class and _InterfaceOptionsCheckButtonTemplate_ standard template.

### Methods
|Name|Description|
|:--|:--|
| SetLabel(label)|Alias for SetText.|
| GetLabel()|Alias for GetText.|
| SetSmall(small)|If true, the widget's label will be displayed with a smaller font than normal.|
| IsSmall()|Returns whether the label is set to be displayed with a smaller font.|
| SetValue(checked)|Alias for SetChecked.|
| GetValue()|Alias for GetChecked.|

### Calls
|Name|Description|
|:--|:--|
| OnClick(checked), OnInput(checked)|Fired (on click)[http://wowprogramming.com/docs/scripts/OnClick]. Passes whether the widget is checked.|
| OnUpdate|Fired (on click)[http://wowprogramming.com/docs/scripts/OnClick].|

### Example
    # Example
    myButton = SushiCheckButton()
    myButton:SetLabel('Salmon')
    myButton:SetSmall(true)
    
    myButton:SetCall('OnClick, function(myButton, checked)
    	if checked then
    		print("You can have small salmon.")
    	else
    		print("You cannot have small salmon.")
    	end
    end)