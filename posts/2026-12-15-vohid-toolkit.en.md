# Vohid TOOLKIT: a toolkit for Windows that I built myself

I don't enjoy repeating the same chores on Windows every day. A port is stuck, a variable is missing from a `.env` file, a system setting needs three different windows. So I gathered all of it into one menu, and **Vohid TOOLKIT** was born.

## How it started

The first version was a single `TOOLKIT.bat` file: a simple menu, a few actions and a UI in Uzbek and English. One file is easy to use: download it and run it. But as features piled up, the file grew and became hard to follow.

## Why I split it into modules

For version two I rebuilt the project. The structure now looks like this:

- **Batch** talks to the user: the menu, the choices, showing results.
- **PowerShell modules** do the real work.
- Each feature is its own module in the `modules/` folder.

This makes adding a feature easy: write a module, plug it into the menu, leave the rest of the code alone.

One more rule: **administrator rights are requested only when they are needed**. Viewing the port list shouldn't trigger a UAC prompt.

## What's inside today

- **Port and local service manager.** Shows which program holds which port. When you're building a backend, this is the thing you reach for most.
- **`.env` checker.** Catches mistakes in environment files before you run anything.

## What's next

- a git changelog generator (v2.2)
- a system cleaner (v2.3)

## Quality

The project runs Pester tests through GitHub Actions and has a manual checklist as well. It is MIT licensed, with a README in Uzbek and English.

## What I learned

1. Even a small tool is better written as modules from day one. Splitting it later costs more time.
2. Asking for permissions when needed beats asking for everything upfront.
3. Without tests, you're nervous after every new release.

The project is open, and you can find it on [my GitHub profile](https://github.com/mmVohid). If you have feedback or ideas, message me on [Telegram](https://t.me/mmVohid).
