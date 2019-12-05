An abstract class for implementing interactive [editboxes](https://wow.gamepedia.com/UIOBJECT_EditBox). Inherits from [Labeled](Labeled).

### Methods
|Name|Description|
|:--|:--|
| SetValue (value) | Sets the text value of the object. |
| GetValue | Returns the text value of the object. Notice this is not always the same as `:GetText`, which is the current edited text. |

### Calls
|Name|Description|
|:--|:--|
| OnText (text), OnInput (text)| Fired when a new text value is confirmed by the user. Passes the new text string. |
| OnUpdate | Fired when the text value is changed by the user, after the other calls have been fired. |