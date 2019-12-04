Check is a [checkbutton](http://wowprogramming.com/docs/widgets/CheckButton) class which inherits from the [TextedClickable](TextedClickable) class.

![Preview](https://github.com/jaliborc/Sushi-3.0/wiki/Images/CheckButton.png)

### Methods
|Name|Description|
|:--|:--|
| SetValue(checked)| Alias for "SetChecked".|
| GetValue()| Alias for "GetChecked".|

### Calls
|Name|Description|
|:--|:--|
| OnClick(checked), OnInput(checked) | Fired on click. Passes whether the widget is checked. |
| OnUpdate() | Fired on click, after the other calls.|

### Example
````lua
myButton = LibStub('Sushi-3.1').Check()
myButton:SetLabel('Salmon')
myButton:SetSmall(true)

myButton:SetCall('OnClick', function(myButton, checked)
  if checked then
    print("You can have small salmon.")
  else
    print("You cannot have small salmon.")
  end
end)
````