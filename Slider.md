Slider is a [slider](https://warcraft.wiki.gg/wiki/UIOBJECT_Slider) class which inherits from [Labeled](Labeled) and uses the native `OptionsSliderTemplate`. It uses a [DarkEdit](DarkEdit) internally to display and edit the current value, and supports mouse-wheel interaction.

![Preview](https://github.com/jaliborc/Sushi-3.0/wiki/Images/Slider.png)

### Methods
|Name|Description|
|:--|:--|
| SetPattern (pattern) | Sets the format used to display the slider's value, where `%s` is the current value. |
| GetPattern | Returns the format string being used to display the slider's value. |
| SetRange (min, max [,minText] [,maxText]) | Sets the slider's minimum and maximum values, and optionally the text displayed at each end. |
| GetRange | Returns the slider's minimum and maximum values, and their labels. |
| SetStep (step), GetStep | Sets/gets the value step, used both for dragging and for the mouse wheel. |
| SetValue (value [,manual]) | Sets the value. Pass `manual = true` to fire the `OnValue`/`OnInput` calls. |
| GetValue | Returns the current value. |

### Calls
|Name|Description|
|:--|:--|
| OnValue (value), OnInput (value)| Fired when the slider's value is changed by the user (dragging, mouse wheel, or typing in the value box). Passes the new value. |
| OnUpdate | Fired after `OnValue` and `OnInput` when user interaction is complete (mouse released or wheel turned). |

### Example
````lua
local slider = LibStub('Sushi-3.2').Slider()
slider:SetLabel('Depth')
slider:SetRange(0, 100, 'Low', 'High')
slider:SetPattern('%s%%') -- show values in percentage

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
