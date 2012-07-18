GlowBox is a [frame](http://wowprogramming.com/docs/widgets/Frame/) class which inherits from [CallHandler](CallHandler) and provides popup boxes as commonly found in in-game tutorials.

![Preview](https://github.com/jaliborc/Sushi-3.0/wiki/Images/GlowBox.jpg)

### Methods
|Name|Description|
|:--|:--|
| SetText(text)|Sets the text to be displayed on the box.|
| GetText()|Returns the text currently being displayed by the box.|

### Calls
|Name|Description|
|:--|:--|
| OnClose|Fired when the box is closed by the user.|

### Example
    myBox = SushiGlowBox()
    myBox:SetText('This is the minimap. It shows the environment around your character.')
    myBox:SetPoint('BOTTOM', Minimap, 'TOP')
    
    myBox:SetCall('OnClose', function(myBox)
    	print('I guess you know what the minimap is.')
    end)