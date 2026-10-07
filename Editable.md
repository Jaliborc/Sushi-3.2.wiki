An abstract class for implementing interactive [editboxes](https://warcraft.wiki.gg/wiki/UIOBJECT_EditBox). Inherits from [Labeled](Labeled).

### Methods
|Name|Description|
|:--|:--|
| SetValue (value) | Sets the text value of the object. |
| GetValue | Returns the text value of the object. Notice this is not always the same as `:GetText`, which is the current edited text. |

### Calls
|Name|Description|
|:--|:--|
| OnText (value), OnInput (value)| Fired when a new text value is confirmed by the user using the enter key. |
| OnUpdate | Fired after `OnText` and `OnInput`. |

Pressing `Escape` reverts the edited text back to the last confirmed value.
