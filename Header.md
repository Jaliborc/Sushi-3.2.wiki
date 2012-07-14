Header is a frame class which inherits from [CallHandler](CallHandler) and provides widgets that only display text.

### Methods
|Name|Description|
|:--|:--|
| SetText (text)|Sets the text to be displayed by the widget.|
| GetText ()|Returns the text currently being displayed by the widget.|
| SetLabel(label)|Alias for "SetText".|
| GetLabel()|Alias for "GetText".|
| SetFont(fonts)|Sets the font object to be used to render the text. "GameFontNormal" by default.|
| GetFont()|Returns the font object currently being used to render the text.|
| SetUnderlined(enable)|Sets whether a white line should appear bellow the text.|
| IsUnderlined()|Returns whether a white line is being displayed bellow the text.|

### Example
    myHeader = SushiHeader()
    myHeader:SetLabel('Header')
    myHeader:SetUnderlined(true)
    
    myText = SushiHeader()
    myText:SetText('This is the power of headers. Great for writing text and sectioning menus.')
    myText:SetFont('GameFontHighlightSmall')