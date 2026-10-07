BoxEdit is an [editbox](https://warcraft.wiki.gg/wiki/UIOBJECT_EditBox) class which inherits from [Editable](Editable) and provides the standard light-bordered text input field, styled after the native `InputBoxTemplate`. It provides no additional API.

### Example
````lua
local box = LibStub('Sushi-3.2').BoxEdit()
box:SetLabel('Salutation')
box:SetValue('Welcome')
box:SetCall('OnText', function(box, value)
  print(value .. ' to World of Warcraft!')
end)
````
