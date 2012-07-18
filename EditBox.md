EditBox is an [editbox](http://wowprogramming.com/docs/widgets/EditBox) class which inherits from [TipOwner](TipOwner) and _InputBoxTemplate_.

![Preview](https://github.com/jaliborc/Sushi-3.0/wiki/Images/EditBox.png)

### Methods
|Name|Description|
|:--|:--|
| SetLabel(label)|Sets the text to be displayed at the top of the widget.|
| GetLabel()|Returns the text displayed at the top of the widget.|
| SetDisabled(disabled)|If set to true, the widget will ignore user interaction and update it's appearance accordingly.|
| IsDisabled()|Returns true if the widget is set to ignore user interaction.|
| SetSmall(small)|If set to true, the widget's label will be displayed with a smaller font than normal.|
| IsSmall()|Returns whether the label is being displayed with a smaller font.|
| SetValue(value)|Alias for "SetText".|
| GetValue()|Alias for "GetText".|

### Calls
|Name|Description|
|:--|:--|
| OnTextChanged (text), OnInput (text)|Fired when the editbox's text is changed by the user. Passes the new text string.|
| OnUpdate|Fired when when the editbox's text is changed by the user, after all the other calls have been fired.|

### Example
    myEdit = SushiEditBox()
    myEdit:SetLabel('Salutation')
    myEdit:SetText("Welcome")
    
    myEdit:SetCall('OnTextChanged', function(myEdit, salutation)
    	print(salutation .. " to World of Warcraft!")
    end)