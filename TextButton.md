TextButton is a [button](http://wowprogramming.com/docs/widgets/Button) class which inherits from the [ButtonBase](ButtonBase) class and _UIPanelButtonTemplate2_ standard template.

### Methods
|Name|Description|
|:--|:--|
| SetLabel (label)|Alias for "SetText".|
| GetLabel ()|Alias for "GetText".|
| SetSmall (small)|If true, the widget's label will be displayed with a smaller font than normal.|
| IsSmall ()|Returns whether the label is set to be displayed with a smaller font.|

### Example
    myButton = SushiTextButton()
    myButton:SetLabel('Bacon')
    myButton:SetSmall(true)
    
    myButton:SetCall('OnClick', function(myButton)
    	print("You've just ordered some small bacon.")
    end)