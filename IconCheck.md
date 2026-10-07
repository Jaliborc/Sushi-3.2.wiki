IconCheck is a class which inherits from [Check](Check) and provides [checkbuttons](https://warcraft.wiki.gg/wiki/UIOBJECT_CheckButton) with illustrative icons displayed to the left of the checkbox.

### Methods
|Name|Description|
|:--|:--|
| SetIcon (icon)|Sets the texture file to be displayed by the widget.|
| GetIcon |Returns the current texture file being displayed by the widget.|

### Example
````lua
local check = LibStub('Sushi-3.2').IconCheck()
check:SetIcon('Interface/Addons/MyAddon/NorrisPic.tga')
check:SetLabel('Chuck Norris')
check:SetCall('OnClick', function(check, mouseButton, checked)
  if checked then
    print("You cannot enable Chuck Norris, Chuck Norris never disables.")
  else
    print("You cannot disable Chuck Norris, Chuck Norris disables you.")
  end
end)
````
