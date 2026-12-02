# adventofcode
Solutions to the adventofcode challenges in Python

## Setting Up
Make sure to create a .env file with the following inside

```
SESSION_COOKIE={your session cookie}
```

And also create a .gitignore file with the following

```
.env
.gitignore
input/
input/*
```

## Getting data
If there happens to be input data, use the following command

```
py get_input_data.py {DAY}
```

This saves the input data as the text file day{DAY}_input.txt so that you can read from it for your solution

## Running solutions
Solutions written as a Python file ```day{DAY}_solution.py``` runs using the following command

```
py day{DAY}_solution.py {parts}
```

For example: ```py day1_solution.py 1``` outputs part 1 of day 1 and ```py day5_solution.py 1 2``` prints part 1 and part 2 of day 5