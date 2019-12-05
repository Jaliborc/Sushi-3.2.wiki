Check is a [checkbutton](http://wowprogramming.com/docs/widgets/CheckButton) class which inherits from the [TextedClickable](TextedClickable) class.

![Preview](https://github.com/jaliborc/Sushi-3.0/wiki/Images/CheckButton.png)

### Methods
|Name|Description|
|:--|:--|
| SetValue(checked)| Alias for "SetChecked".|
| GetValue()| Alias for "GetChecked".|

### Example
````lua
local check = LibStub('Sushi-3.1').Check()
check:SetLabel('Salmon')
check:SetSmall(true)
check:SetCall('OnClick', function(check, mouseButton, checked)
  if checked then
    print("You can have small salmon.")
  else
    print("You cannot have small salmon.")
  end
end)
````