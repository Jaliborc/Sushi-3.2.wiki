Group is a [frame](https://wow.gamepedia.com/UIOBJECT_Frame) class which inherits from [Callable](Callable) and allows to quickly generate entire menus. The menus are automatically updated and arranged.

![Preview](https://github.com/jaliborc/Sushi-3.0/wiki/Images/Group.png)

### Methods
|Name|Description|
|:--|:--|
| SetChildren(method), SetContent(method)|Sets the group's handler function for generating content.|
| UpdateChildren(), Update()|Forces the group's content to re-build.|
| CreateChild(name), Create(name)|Creates a new Sushi widget for the given class name and a binds it to the group's content and layout. Should be called only by the group's generation handler (see "SetChildren").|
| CreateBreak(), AddBreak(), LineBreak()|Adds a break to the group's layout. Should be called only by the group's generation handler (see "SetChildren").|
| BindChild(child), AppendChild(child), AddChild(child), Bind(child), Add(child), Append(child)|Adds the given frame to the group's layout. Should be called only by the group's generation handler (see "SetChildren").|
| SetOrientation(orient)|Sets the orientation of the group's layout. Possible values are "VERTICAL" and "HORIZONTAL". Vertical by default.|
| GetOrientation()|Returns the orientation for the group's layout.|
| SetResizing(resize)|Sets in which direction the group should grow to fit all the content. Possible values are "VERTICAL" and "HORIZONTAL". Vertical by default.|
| GetResizing()|Returns the group's resizing orientation.|

### Calls
|Name|Description|
|:--|:--|
| OnUpdate|Fired whenever one of the group's children fires "OnUpdate", before re-initializing the content.|
| OnInput|Fired whenever one of the group's children fires "OnInput", unless an "OnInput" handler is set for the child.|

### Example
````lua
local group = Sushi.Group(parent)
group:SetPoint('TOPLEFT')
group:SetChildren(function()
  for i = 1, 12 do
    group:Add('HelpButton').left = 0
    group:Add('HelpButton').left = 0
    group:AddBreak()
  end
end)
````