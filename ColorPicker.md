ColorPicker is a color selection button which inherits from the [TextedClickable](TextedClickable) class. It displays a color swatch and, when clicked, opens the native color picker dialog.

![Preview](https://github.com/jaliborc/Sushi-3.0/wiki/Images/ColorPicker.jpg)

### Methods
|Name|Description|
|:--|:--|
| SetColor (color), SetValue (color) | Sets the current value using a `color mixin` object. |
| GetColor, GetValue |Returns the current value as a `color mixin` object. |
| HasAlpha | Returns whether alpha is enabled (i.e. the current value has a numeric `a` channel). |

### Calls
|Name|Description|
|:--|:--|
| OnColor (color), OnInput (color) | Fired when a new color or alpha is selected by the user. |
| OnUpdate | Fired after the color selection dialog is closed. |

### Example
````lua
local picker = LibStub('Sushi-3.2').ColorPicker()
picker:SetLabel('Lipstick Color')
picker:SetValue(CreateColor(1, 0, 0))
picker:SetCall('OnColor', function(picker, color)
 if color.r > .8 then
  print("Too much red.")
 elseif color.g < .4 then
  print("Just a little greener, please?")
 else
  print("That is a beautiful color!")
 end
end)
````
