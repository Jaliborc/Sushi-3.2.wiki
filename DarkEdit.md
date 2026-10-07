DarkEdit is an [editbox](https://warcraft.wiki.gg/wiki/UIOBJECT_EditBox) class which inherits from [Editable](Editable) and implements the small, dark, centered value display commonly seen next to sliders, styled after the native `InputBoxScriptTemplate`. It is used internally by [Slider](Slider).

Unlike a regular editbox, `DarkEdit` automatically resizes to fit the current value, and it supports a pattern where `%s` is replaced by the value, with the surrounding text displayed on a separate, non-editable background.

### Methods
|Name|Description|
|:--|:--|
| SetPattern (pattern) | Sets the format used to display the value, where `%s` is the current value. For example, `'%s%'` displays `50` as `50%`. |
| GetPattern | Returns the pattern string, with `%s` representing the value position. |

### Calls
Inherited from [Editable](Editable): `OnText`, `OnInput`, `OnUpdate`.

### Example
````lua
local edit = LibStub('Sushi-3.2').DarkEdit(parent, 50, '%s%')
edit:SetCall('OnInput', function(edit, value)
  print('New value:', value)
end)
````
