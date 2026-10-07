Group is a [frame](https://warcraft.wiki.gg/wiki/UIOBJECT_Frame) class which inherits from [Callable](Callable) and allows to quickly generate entire menus. The menus are automatically updated and arranged.

![Preview](https://github.com/jaliborc/Sushi-3.0/wiki/Images/Group.png)

### Methods
|Name|Description|
|:--|:--|
| SetChildren (call) | Adds an `OnChildren` handler for generating content and forces an update. |
| UpdateChildren | Forces the group content to re-build. |
| Add (name or object [, args]) | Adds a frame to the layout. If a Sushi class name is provided, generates a new frame using `args`. Should only be called during `OnChildren`. |
| AddBreak | Adds a break to the layout. Should only be called during `OnChildren`.|
| ReleaseChildren | Releases and removes all children from the layout. |
| IterateChildren | Returns an iterator over the group's children. |
| NumChildren | Returns the number of children in the group. |
| SetOrientation (orientation) |Sets the orientation of the group layout. Valid values are `VERTICAL` and `HORIZONTAL`. |
| GetOrientation | Returns the orientation for the group's layout. |
| SetResizing (resizing)|Sets in which direction the group should grow to fit all the content. Possible values are `VERTICAL` and `HORIZONTAL`. |
| GetResizing | Returns the group's resizing orientation.|
| SetBackdrop (template) | Sets a pooled backdrop frame behind the group's content. Accepts a template name (e.g. `TooltipBackdropTemplate`), or `nil` to remove it. |
| GetBackdrop | Returns the backdrop template in use. |

### Calls
|Name|Description|
|:--|:--|
| OnResize | Fired whenever the group changes dimensions. |
| OnChildren | Fired during the content generation stage. |

### Layout Properties
Children may be positioned using the properties `left`, `right`, `top`, `bottom` (margins, in pixels) and `centered` (boolean). Setting `centered = true` centers the child along the layout's cross axis.

### Example
````lua
local group = LibStub('Sushi-3.2').Group(parent)
group:SetPoint('TOPLEFT')
group:SetOrientation('VERTICAL')
group:SetChildren(function(group)
  for i = 1, 12 do
    group:Add('Check', 'Salmon #' .. i)
    group:AddBreak()
  end
end)
````
