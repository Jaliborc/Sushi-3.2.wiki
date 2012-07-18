TextButton is a [button](http://wowprogramming.com/docs/widgets/Button) class which inherits from [ButtonBase](ButtonBase) and _UIPanelButtonTemplate2_.

![Preview](https://github.com/jaliborc/Sushi-3.0/wiki/Images/TextButton.png)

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