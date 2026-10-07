Glowbox is a [frame](https://warcraft.wiki.gg/wiki/UIOBJECT_Frame) class which inherits from [Callable](Callable) and provides popup boxes as commonly found in in-game tutorials.

![Preview](https://github.com/jaliborc/Sushi-3.0/wiki/Images/GlowBox.jpg)

### Methods
|Name|Description|
|:--|:--|
| SetText (text)|Sets the text to be displayed on the box.|
| GetText |Returns the text currently being displayed by the box.|
| SetDirection (direction)|Sets the arrow direction. Valid values are `BOTTOM`, `TOP`, `LEFT` and `RIGHT`.|
| GetDirection |Returns the current arrow direction.|

### Calls
|Name|Description|
|:--|:--|
| OnClose|Fired when the box is closed by the user.|

### Example
````lua
local box = LibStub('Sushi-3.2').Glowbox()
box:SetText('This is the minimap. It shows the environment around your character.')
box:SetPoint('BOTTOM', Minimap, 'TOP')
box:SetCall('OnClose', function(box)
 print('I guess you know what the minimap is.')
end)
````