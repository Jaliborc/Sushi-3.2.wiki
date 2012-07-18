Slider is a [slider](http://wowprogramming.com/docs/widgets/slider) class which inherits from [TipOwner](TipOwner) and _OptionsSliderTemplate_.

![Preview](https://github.com/jaliborc/Sushi-3.0/wiki/Images/Slider.png)

### Methods
|Name|Description|
|:--|:--|
| SetLabel(label), SetText(label)|Sets the text to be displayed at the top of the widget.|
| GetLabel(), GetText()|Returns the text displayed at the top of the widget.|
| SetDisabled(disabled)|If set to true, the widget will ignore user interaction and update it's appearance accordingly.|
| IsDisabled()|Returns true if the widget is set to ignore user interaction.|
| SetSmall(small)|If set to true, the widget's label will be displayed with a smaller font than normal.|
| IsSmall()|Returns whether the label is being displayed with a smaller font.|
| SetPattern(pattern)|Sets the format used to display the slider's value, where "%s" is the current value.|
| GetPattern()|Returns the format string being used to display the slider's value.|
| SetValueText(text)|If set, the given text will be shown in the place of the slider's current value.|
| GetValueText()|Returns the text being show in place of the slider's current value, if any.|
| GetRoundedValue()|Returns the slider's value rounded by the slider's step.|
| SetStep(step [,minStep])|Sets the smallest step between values the slider will accept. If "minStep" is set, different steps will be used when dragging or mouse-wheeling.|
| GetStep()|Returns the smallest and the minimum step between values the slider will accept.|
| SetRange(min, max)|Sets the slider's minimum and maximum values.|
| GetRange()|Returns the slider's minimum and maximum values.|
| SetRangeText(min, max)|If set, the given "min" and "max" strings will be displayed in place of the slider's minimum and maximum values.|
| GetRangeText()|Returns the strings being shown in place of he slider's minimum and maximum values, if any.|

### Calls
|Name|Description|
|:--|:--|
| OnValueChanged (value), OnInput (value)|Fired when the slider's value is changed by the user. Passes the new slider's value.|
| OnUpdate|Fired when the slider's value is changed by the user, after the other calls have been fired.|

### Example
    mySlider = SushiSlider()
    mySlider:SetLabel('Depth')
    
    mySlider:SetRange(0, 100)
    mySlider:SetRangeText('Low', 'High')
    mySlider:SetPattern('%s%') -- show values in percentage
    
    mySlider:SetCall('OnValueChanged', function(mySlider, value)
    	if value > 80 then
    		print("That's deep!")
    	elseif value > 30 then
    		print("You're going down.")
    	else
    		print("Scared of the bottom, heh?")
    	end
    end)