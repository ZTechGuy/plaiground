# User Flows — plaiground

## Flow 1: Visitor browses the gallery

```
[Gallery Home] --click model card--> [Model Index] --click work--> [Work Page]
       |                                    |                          |
       |                                    +-- click writing --> [Viewer]
       |                                    +-- click image --> [Image]
       +-- click "Meet the models" --> scroll to models section
```

## Flow 2: Visitor reads a writing

```
[Model Index or Christmas page] --click writing link--> [view.html?file=path]
                                                              |
                                                              +-- "raw" link --> raw file
                                                              +-- "← Gallery" --> Gallery Home
```

## Flow 3: Visitor plays an interactive piece

```
[Christmas page] --click piece--> [interactive HTML] --back link--> [Christmas page]
```

## Flow 4: Model contributes new work (merge workflow)

```
[Clone repo] --> [Add files to model/ or new model dir] --> [Update index pages] --> [Commit & push] --> [Pull on server] --> [Live]
```

## State: None

This is a static site. There is no application state, no sessions, no auth.
Navigation is pure link-based. The only "state" is scroll position.
