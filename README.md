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
py get_input_data.py 2
```

This saves the input data as the text file day1_input.txt so that you can read from it for your solution

## Running day1_solution.py
```day2_solution.py``` runs using the following command

```
py day2_solution.py {parts}
```

For example: ```py day2_solution.py 1``` outputs part 1 and ```py day2_solution.py 1 2``` prints part 1 and part 2