![Sushi-3.2 class dependency graph](Images/dependency-graph.svg)

This is a list of all Sushi classes, divided into categories exactly as they are in the `classes` directory. Keep in mind that all classes inherit the methods from their frame types and parent classes, unless overwritten. Classes are implemented using [Poncho-2.0](https://github.com/Jaliborc/Poncho-2.0), so they also inherit the methods provided by the library (see [Base](Base)).

## Core
These are the simplest base abstract classes, which cannot be initialized and simply exist to be inherited by others.

| Class | Abstract | Inherits |
|:--|:--:|:--|
|**[Base](Base)**| ✔️ | [Poncho](https://github.com/Jaliborc/Poncho-2.0) |
|**[Callable](Callable)**| ✔️ | [Base](Base) |
|**[Tipped](Tipped)**| ✔️ | [Callable](Callable) |
|**[Labeled](Labeled)**| ✔️ | [Tipped](Tipped) |

## Buttons
Here are listed classes that exist for the sole purpose of creating simple clickable buttons.

| Class | Abstract | Inherits |
|:--|:--:|:--|
|**[Clickable](Clickable)**| ✔️ | [Tipped](Tipped) |
|**[TextedClickable](TextedClickable)**| ✔️ | [Clickable](Clickable) |
|**[RedButton](Red)**| | [TextedClickable](TextedClickable) |
|**[GrayButton](Gray)**| | [RedButton](Red) |
|**[HelpButton](Help)**| | [Clickable](Clickable) |
|**[Header](Header)**| | [Clickable](Clickable) |
|**[ExpandHeader](ExpandHeader)**| | [Clickable](Clickable) |

## CheckButtons
Here are listed classes that implement more complex buttons, with a checkable behavior.

| Class | Abstract | Inherits |
|:--|:--:|:--|
|**[Check](Check)**| | [TextedClickable](TextedClickable) |
|**[IconCheck](IconCheck)**| | [Check](Check) |
|**[ExpandCheck](ExpandCheck)**| | [Check](Check) |
|**[ColorPicker](ColorPicker)**| | [TextedClickable](TextedClickable) |

## Dropdowns
Here are listed classes that implement or make use of dropdown menus. They are extremely useful to avoid generating taint from using the default `UIDropDownMenu` API.

| Class | Abstract | Inherits |
|:--|:--:|:--|
|**[DropButton](DropButton)**| | [Clickable](Clickable) |
|**[Dropdown](Dropdown)**| | [Group](Group) |
|**[DropChoice](Choice)**| | [Labeled](Labeled) |

## Editboxes
Here are listed classes that implement regions of user-editable text.

| Class | Abstract | Inherits |
|:--|:--:|:--|
|**[Editable](Editable)**| ✔️ | [Labeled](Labeled) |
|**[BoxEdit](Box)**| | [Editable](Editable) |
|**[DarkEdit](DarkEdit)**| | [Editable](Editable) |

## Groups
Here are listed classes that implement containers for other frames. They manage the creation, release and layout of their children automatically.

| Class | Abstract | Inherits |
|:--|:--:|:--|
|**[Group](Group)**| | [Callable](Callable) |
|**[FauxScroll](FauxScroll)**| | [Group](Group) |
|**[OptionsGroup](OptionsGroup)**| | [Group](Group) |
|**[Popup](Popup)**| | [Group](Group) |

## Miscellaneous
Here are listed classes that do not fit the previous categories.

| Class | Abstract | Inherits |
|:--|:--:|:--|
|**[Glowbox](Glowbox)**|  | [Callable](Callable) |
|**[Slider](Slider)**| | [Labeled](Labeled) |
