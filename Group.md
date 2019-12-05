Group is a [frame](https://wow.gamepedia.com/UIOBJECT_Frame) class which inherits from [Callable](Callable) and allows to quickly generate entire menus. The menus are automatically updated and arranged.

![Preview](https://github.com/jaliborc/Sushi-3.0/wiki/Images/Group.png)

### Methods
|Name|Description|
|:--|:--|
| SetChildren (call) | Adds an `OnChildren` handler function for generating content and forces an update. |
| UpdateChildren | Forces the group's content to re-build. |
| Add (name or object [, args]) | Adds a frame to the layout. If a Sushi class name is provided, generates a new frame using `args`. Should only be called during `OnChildren`. |
| AddBreak | Adds a break to the layout. Should only be called during `OnChildren`.|
| SetOrientation (orient) |Sets the orientation of the group's layout. Possible values are `VERTICAL` and `HORIZONTAL`. |
| GetOrientation | Returns the orientation for the group's layout. |
| SetResizing (resize)|Sets in which direction the group should grow to fit all the content. Possible values are `VERTICAL` and `HORIZONTAL`. |
| GetResizing | Returns the group's resizing orientation.|

### Calls
|Name|Description|
|:--|:--|
| OnResize | Fired whenever the group changes dimensions. |
| OnChildren | Fired during the content generation stage. |

### Example
````lua
local group = Sushi.Group(parent)
group:SetPoint('TOPLEFT')
group:SetOrientation('VERTICAL')
group:SetChildren(function()
  for i = 1, 12 do
    group:Add('HelpButton').left = 0
    group:Add('HelpButton').left = 0
    group:AddBreak()
  end
end)
````