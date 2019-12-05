An abstract class for implementing interactive [editboxes](https://wow.gamepedia.com/UIOBJECT_EditBox).

### Methods
|Name|Description|
|:--|:--|
| SetValue (value) | Sets the text value of the object. Notice this is not the same as `:SetText`, which is the currently visible text. |
| GetValue | Returns the text value of the object. |

### Calls
|Name|Description|
|:--|:--|
| OnText (text), OnInput (text)| Fired when the text value is changed by the user. Passes the new text string. |
| OnUpdate | Fired when the text value is changed by the user, after the other calls have been fired. |