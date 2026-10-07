Check is a [checkbutton](https://warcraft.wiki.gg/wiki/UIOBJECT_CheckButton) class which inherits from the [TextedClickable](TextedClickable) class and provides the standard in-game checkbox appearance, using the native `UI-CheckBox-*` textures.

![Preview](https://github.com/jaliborc/Sushi-3.0/wiki/Images/CheckButton.png)

### Methods
|Name|Description|
|:--|:--|
| SetValue (checked)| Alias for `:SetChecked`.|
| GetValue | Alias for `:GetChecked`.|

### Calls
Inherited from [Clickable](Clickable): `OnClick (button [,value])`, `OnInput`, `OnUpdate`. `value` is the checked state.

### Example
````lua
local check = LibStub('Sushi-3.2').Check()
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
