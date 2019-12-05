EditBox is an [editbox](https://wow.gamepedia.com/UIOBJECT_EditBox) class which inherits from [Editable](Editable) and _InputBoxTemplate_. It provides no additional API.

![Preview](https://github.com/jaliborc/Sushi-3.0/wiki/Images/EditBox.png)

### Example
````lua
local box = LibStub('Sushi-3.1').BoxEdit()
box:SetLabel('Salutation')
box:SetValue('Welcome')
box:SetCall('OnTextChanged', function(box, value)
  print(value.. " to World of Warcraft!")
end)
````