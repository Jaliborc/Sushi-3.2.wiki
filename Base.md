Base is the core class of Sushi-3.2, from which all others derive from. It is, in a sense, the library pipeline itself. It is defined in `Sushi-3.2.lua` instead of a separate `.lua` file like all other classes. It is an alias for the [Poncho-2.0](https://github.com/Jaliborc/Poncho-2.0) base class, extended with:

* Functionality required for class versioning.
* Clearing all lower case fields on `:Reset`.
* Automatic chaining of all `Set*`, `Fire*`, `Show` and `Hide` methods (they return the object they were called on).

All other classes inherit the full Poncho API. The most relevant methods are:

|Name|Description|
|:--|:--|
| New (parent) | Generates a new frame, parented to `parent`. |
| Reset | Clears the object's state so it can be re-used. |
| Release | Resets the object and returns it to the frame pool. |
| SetCall (call, func [,index]) | Adds a handler for a call. If `index` is provided, the handler is replaced. |
| GetCall (call) | Returns a handler for a call, if any. |
| GetCalls (call) | Returns the list of handlers for a call. |
| FireCalls (call, ...) | Fires all handlers registered for a call, passing the given arguments. |
| SetKeys (keys) | Sets multiple properties from a table, chaining any `Set*` methods. |
| SetTip (title, text) | Sets a mouse-hover tooltip. |
| SetPoint, SetSize, SetWidth, SetHeight, SetEnabled, ... | Standard frame methods, all returning the object for chaining. |
