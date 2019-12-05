Slider is a [slider](https://wow.gamepedia.com/UIOBJECT_Slider) class which inherits from [Labeled](Labeled) and _OptionsSliderTemplate_. Uses a [DarkEdit](DarkEdit) internally.

![Preview](https://github.com/jaliborc/Sushi-3.0/wiki/Images/Slider.png)

### Methods
|Name|Description|
|:--|:--|
| SetPattern (pattern) | Sets the format used to display the slider's value, where "%s" is the current value.|
| GetPattern | Returns the format string being used to display the slider's value. |
| SetRange (min, max [,minText] [,maxText]) | Sets the slider's minimum and maximum values. |
| GetRange | Returns the slider's minimum and maximum values. |

### Calls
|Name|Description|
|:--|:--|
| OnValue (value), OnInput (value)| Fired when the slider's value is changed by the user. Passes the new value. |
| OnUpdate | Fired after `OnValue` and `OnInput` when user interaction is complete. |

### Example
````lua
local slider = LibStub('Sushi-3.1').Slider()
slider:SetLabel('Depth')
slider:SetRange(0, 100, 'Low', 'High')
slider:SetPattern('%s%') -- show values in percentage
    
slider:SetCall('OnValue', function(slider, value)
 if value > 80 then
  print("That's deep!")
 elseif value > 30 then
  print("You're going down.")
 else
  print("Scared of the bottom, heh?")
 end
end)
````