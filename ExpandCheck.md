ExpandCheck is a [checkbutton](https://warcraft.wiki.gg/wiki/UIOBJECT_CheckButton) class which inherits from [Check](Check) and adds an extra plus/minus toggle button to the left of the checkbox. It is useful for rows that can both be enabled/disabled and expanded to reveal more content.

### Methods
|Name|Description|
|:--|:--|
| SetExpanded (can [,is]) | Sets whether the expand button is available (`can`), and whether the row is currently expanded (`is`). When `can` is false, the toggle is grayed out. |
| IsExpanded | Returns two values: whether the toggle is available, and whether the row is expanded. |

### Calls
|Name|Description|
|:--|:--|
| OnExpand (expanded) | Fired when the toggle button is clicked. Passes the new expanded state. |
| OnUpdate | Fired after `OnExpand`. |

The checkbox itself behaves exactly like [Check](Check) (`OnClick`, `OnInput`, etc.).

### Example
````lua
local expand = LibStub('Sushi-3.2').ExpandCheck(group, 'Salmon', false)
expand:SetCall('OnClick', function(expand)
  print("Salmon enabled:", expand:GetValue())
end)
expand:SetCall('OnExpand', function(expand, isExpanded)
  print("Salmon details expanded:", isExpanded)
end)
````
