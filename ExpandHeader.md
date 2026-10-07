ExpandHeader is a [button](https://warcraft.wiki.gg/wiki/Widget_API#Button) class which inherits from [Clickable](Clickable) and provides section headers with an expand/collapse arrow, styled after the native `SettingsExpandableSectionTemplate` used in the game's settings panels.

Unlike [Header](Header), clicking the header does not simply fire `OnClick`, it also toggles its checked (expanded) state. This makes it ideal for collapsing/uncollapsing the contents of a [Group](Group).

### Methods
|Name|Description|
|:--|:--|
| SetChecked (checked) | Sets whether the header is expanded (arrow pointing down) or collapsed (arrow pointing right). |
| GetChecked | Returns the expansion state. |
| SetLabel (text), SetText (text) | Sets the text displayed by the header. |
| GetLabel, GetText | Returns the header's text. |
| SetWidth (width) | Manually sets the header's width, disabling automatic sizing. |
| SetJustifyH (justify) | Sets the horizontal text justification. |
| GetJustifyH | Returns the horizontal text justification. |

`SetValue`/`GetValue` and `SetExpanded`/`IsExpanded` are aliases of `SetChecked`/`GetChecked`.

### Calls
Inherited from [Clickable](Clickable): `OnClick`, `OnInput`, `OnUpdate`. `OnClick` fires **after** the expanded state has been toggled.

### Example
````lua
local header = LibStub('Sushi-3.2').ExpandHeader(group, 'Settings')
header:SetCall('OnClick', function(header)
  group:SetShown(header:GetChecked())
end)
````
