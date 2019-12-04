This is a list of all Sushi classes, divided into categories exactly as they are in the `classes` directory. Keep in mind that all classes inherit the methods from their frame types and parent classes, unless overwritten. Classes are implemented using [Poncho-2.0](https://github.com/Jaliborc/Poncho-2.0), so they also inherit the methods provided by the library.

:warning: Documentation for multiple classes originally written for 3.0 not be up to date.

## Core
These are the simplest base abstract classes, which cannot be initialized and simply exist to be inherited by others.

|Class| Abstract |
|:--|:--|
|[Callable](Callable)| ✔️ |
|[Labeled](Labeled)| ✔️ |
|[Tipped](Tipped)| ✔️ |

## Buttons
Here are listed classes that exist for the sole purpose of creating simple clickable buttons.

|Class| Abstract |
|:--|:--|
|[Clickable](Clickable)| ✔️ |
|[GrayButton](GrayButton)| |
|[Header](Header)| |
|[Help](Help)| |
|[RedButton](RedButton)| |
|[TextedClickable](TextedClickable)| ✔️ |

## CheckButtons
Here are listed classes that implement more complex buttons, with a checkable behavior.

|Class| Abstract |
|:--|:--|
|[Check](Check)| |
|[ColorPicker](ColorPicker)| |
|[ExpandCheck](ExpandCheck)| |
|[IconChecck](IconChecck)| |

## Dropdowns
Here are listed classes that implement or make use of dropdown menus. They are extremely useful to avoid generating taint from using the default `UIDropDownMenu` API.

|Class| Abstract |
|:--|:--|
|[DropButton](DropButton)| |
|[DropChoice](DropChoice)| |
|[Dropdown](Dropdown)| |