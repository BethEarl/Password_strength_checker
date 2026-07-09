# PASSWORD STRENGTH CHECKER
Password strength checker is a tool that helps you determine the strength of your password. It evaluates your password based on various criteria such as length, and mixups of special characters and alphanumeric for complexity and common password checks to provide feedback on how secure your password is.
## how to use 

```
python password_checker.py
```
## strength criteria
- Length: A strong password should be at least 8 characters long, any password shorter than this fails automatically.
- Complexity: A strong password should include a mix of uppercase letters, lowercase letters, numbers, and special characters.
And when it contains only one of the criteria it is considered weak, when it contains two or three, the strength is considered medium, and when all four criteria checks, it is considered strong.
## Example output
```
Enter a password to check: MyP@ssw0rd_1
password strength is strong

```
- Common Password Check: passwords matching a list of frequently used/breached passwords are flagged as too common, regardless of length or complexity.