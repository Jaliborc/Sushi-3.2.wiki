TextureDropdown is a [frame](http://wowprogramming.com/docs/widgets/frame) class which provides dropdowns for selecting [textures](http://www.wowpedia.org/API_Texture_SetTexture) or [backdrops](http://www.wowpedia.org/Backdrop). Inherits from [Dropdown](Dropdown). Uses [Group](Group) and [TextureButton](TextureButton) for the line listing.

![Preview](https://github.com/jaliborc/Sushi-3.0/wiki/Images/TextureDropdown.jpg)

### Methods
|Name|Description|
|:--|:--|
| AddLine(value, file [,tip])|Adds a new line to the dropdown, identified by "value". If a line with the same value already exists, replaces it. If "file" is not provided, "value" will be used as the texture file path (string) or backdrop (table) to be displayed. If "tip" is set, a mouse-hover tooltip will be provided for the tab.|
| GetButtonSize()|Returns the width and height (single value) of the displayed TextureButtons.|

### Example
    myDrop = SushiDropdown()
    myDrop:SetLabel('Choose a Texture')
    
    myDrop:AddLine(1, 'Interface//AddOns//MyAddon//SomeTexture.tga')
    myDrop:AddLine('Interface//AddOns//MyAddon//OtherTexture.tga')
    myDrop:AddLine(2, {
    	bgFile = 'Interface\\DialogFrame\\UI-DialogBox-Background-Dark',
    	edgeFile = 'Interface\\DialogFrame\\UI-DialogBox-Border',
    },
    'Dialog Border')
    
    myDrop:SetCall('OnInput', function(myDrop, value)
    	if value == 1 then
    		print("Some texture was selected.")
    	elseif value == "Interface//AddOns//MyAddon//OtherTexture.tga" then
    		print("Another texture was selected.")
    	elseif value == 2 then
    		print("You have selected a nice dialog border.")
    	end
    end)