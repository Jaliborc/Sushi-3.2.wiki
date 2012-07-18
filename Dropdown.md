Dropdown is a [frame](http://wowprogramming.com/docs/widgets/frame) class which inherits from [TipOwner](TipOwner) and _UIDropDownMenuTemplate_.

![Preview](https://github.com/jaliborc/Sushi-3.0/wiki/Images/Dropdown.png)

### Methods
|Name|Description|
|:--|:--|
| SetLabel(label), SetText(label)|Sets the text to be displayed at the top of the widget.|
| GetLabel(), GetText()|Returns the text displayed at the top of the widget.|
| SetDisabled(disabled)|If set to true, the widget will ignore user interaction and update it's appearance accordingly.|
| IsDisabled()|Returns true if the widget is set to ignore user interaction.|
| SetSmall(small)|If set to true, the widget's label will be displayed with a smaller font than normal.|
| IsSmall()|Returns whether the label is being displayed with a smaller font.|
| SetValue(value)|Sets which line is selected in the dropdown, identified by "value".|
| AddLine(value [,name] [,tip])|Adds a new line to the dropdown, identified by "value". If a line with the same value already exists, replaces it. If "name" is not provided, "value" will be used as the display text. If "tip" is set, a mouse-hover tooltip will be provided for the tab.|
| GetLine(value)|Returns the display name and tooltip text for the given line, identified by "value".|
| NumLines()|Returns the number of lines added to the dropdown.|
| IterateLines()|Iterates all the dropdown's lines.|
| ClearLines()|Wipes all the dropdown's lines.|

### Calls
|Name|Description|
|:--|:--|
| OnSelection (value), OnInput (value)|Fired when a dropdown's line is selected by the user. Passes the line's identifier value.|
| OnUpdate|Fired when a dropdown's line is selected by the user, after the other calls.|

### Example
    myDrop = SushiDropdown()
    myDrop:SetLabel('Fruits')
    
    myDrop:AddLine(1, 'Banana')
    myDrop:AddLine('Strawberry')
    myDrop:AddLine(2, 'Apple', 'The apple is the pomaceous fruit of the apple tree, species Malus domestica in the rose family.')
    
    myDrop:SetCall('OnInput', function(myDrop, value)
    	if value == 1 then
    		print("Are you a monkey?!")
    	elseif value == "Strawberry" then
    		print("Do you want sugar in your strawberries?")
    	elseif value == 2 then
    		print("Don't like windows, heh?")
    	end
    end)