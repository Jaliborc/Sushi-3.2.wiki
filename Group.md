Group is a [frame](http://wowprogramming.com/docs/widgets/frame) class which inherits from [CallHandler](CallHandler) and allows to quickly generate entire menus. The menus are automatically updated and arranged.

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
    myGroup = SushiGroup()
    myGroup:SetContent(function()
    	myPicker = myGroup:Create('ColorPicker') -- creates a SushiColorPicker
    	myPicker:SetLabel('Fish Color')
    	myPicker:SetValue(.8, 1, .8)
    	
    	myCheck = myGroup:Create('CheckButton')
    	myCheck:SetLabel('Accept Frozen Fish')
    	myCheck:SetValue(true)
    	
    	myGroup:AddBreak()
    	
    	myPicker = myGroup:Create('ColorPicker')
    	myPicker:SetLabel('Meat Color')
    	myPicker:SetValue(1, .8, .8)
    	
    	myCheck = myGroup:Create('CheckButton')
    	myCheck:SetLabel('Accept Frozen Meat')
    	myCheck:SetValue(false)
    end)