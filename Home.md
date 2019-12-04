This is a list of all Sushi classes, divided into categories exactly as they are in the `classes` directory. Keep in mind that all classes inherit the methods from their frame types and parent classes, unless overwritten. Classes are implemented using [Poncho-2.0](https://github.com/Jaliborc/Poncho-2.0), so they also inherit the methods provided by the library.

_:warning: Documentation for multiple classes originally written for Sushi-3.0. Might not be up to date._

## Core
These are the simplest base abstract classes, which cannot be initialized and simply exist to be inherited by others.

| Class | Abstract | Inherits |
|:--|:--:|:--|
|**[Base](Base)**| ✔️ | [Poncho-2.0](https://github.com/Jaliborc/Poncho-2.0) |
|**[Callable](Callable)**| ✔️ | [Base](Base) |
|**[Labeled](Labeled)**| ✔️ | [Tipped](Tipped) |
|**[Tipped](Tipped)**| ✔️ | [Callable](Callable) |

## Buttons
Here are listed classes that exist for the sole purpose of creating simple clickable buttons.

| Class | Abstract | Inherits |
|:--|:--:|:--|
|**[Clickable](Clickable)**| ✔️ | [Tipped](Tipped) |
|**[GrayButton](GrayButton)**| | [RedButton](RedButton) |
|**[Header](Header)**| | [Clickable](Clickable) |
|**[Help](Help)**| | [Clickable](Clickable) |
|**[RedButton](RedButton)**| | [TextedClickable](TextedClickable) |
|**[TextedClickable](TextedClickable)**| ✔️ | [Clickable](Clickable) |

## CheckButtons
Here are listed classes that implement more complex buttons, with a checkable behavior.

| Class | Abstract | Inherits |
|:--|:--:|:--|
|**[Check](Check)**| | [TextedClickable](TextedClickable) |
|**[ColorPicker](ColorPicker)**| | [TextedClickable](TextedClickable) |
|**[ExpandCheck](ExpandCheck)**| | [Check](Check) |
|**[IconChecck](IconChecck)**| | [Check](Check) |

## Dropdowns
Here are listed classes that implement or make use of dropdown menus. They are extremely useful to avoid generating taint from using the default `UIDropDownMenu` API.

| Class | Abstract | Inherits |
|:--|:--:|:--|
|**[DropButton](DropButton)**| | [Clickable](Clickable) |
|**[DropChoice](DropChoice)**| | [Labeled](Labeled) |
|**[Dropdown](Dropdown)**| | [Group](Group) |

## Editboxes
Here are listed classes that implement regions of user-editable text.

| Class | Abstract | Inherits |
|:--|:--:|:--|
|**[Editable](Editable)**| ✔️ | [Labeled](Labeled) |
|**[BoxEdit](BoxEdit)**| | [Editable](Editable) |
|**[DarkEdit](DarkEdit)**| | [Editable](Editable) |

## Groups
Here are listed classes that implement containers for other frames. They manage the creation, release and layout of their children automatically.

| Class | Abstract | Inherits |
|:--|:--:|:--|
|**[CreditsGroup](CreditsGroup)**|  | [OptionsGroup](OptionsGroup) |
|**[FauxScrollGroup](FauxScrollGroup)**| | [Group](Group) |
|**[Group](Group)**| | [Callable](Callable) |
|**[OptionsGroup](OptionsGroup)**| | [Group](Group) |

## Miscellaneous
Here are listed classes that do not fit the previous categories.

| Class | Abstract | Inherits |
|:--|:--:|:--|
|**[Glowbox](Glowbox)**|  | [Callable](Callable) |
|**[Popup](Popup)**| | [Base](Base) |
|**[Slider](Slider)**| | [Labeled](Labeled) |
