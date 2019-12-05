Base is the core class of Sushi-3.1, from which all others derive from. It is, in a sense, the library pipeline itself. It is defined in `Sushi-3.1.lua` instead of a separate `.lua` file like all other classes.

It implements:
* Functionality required for class versioning.
* Clearing all lower case fields on `:Reset`.