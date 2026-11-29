# White-Box Testing Report

## Student Management System

**Course:** Software Quality Engineering (SQE)\
**Testing Technique:** White-Box Testing\
**Selected Function:** `login()`\
**Testing Framework:** Pytest 9.2.0\
**Total Test Cases:** 5\
**Execution Result:** 5 Passed, 0 Failed

------------------------------------------------------------------------

## 1. Introduction

This report presents the white-box testing performed on the `login()`
function of the Student Management System. White-box testing examines
the internal structure and logic of the source code. The objective was
to identify the function's decision points, calculate its cyclomatic
complexity, determine independent execution paths, and design test cases
to exercise those paths.

## 2. Selected Function and Justification

The `login()` function was selected because it contains several
conditional statements and different execution paths. It checks whether
a user is already logged in, handles GET and POST requests, verifies
whether the submitted email belongs to an existing user, and validates
the user's password.

These conditions make the function suitable for Control Flow Graph (CFG)
analysis and cyclomatic complexity calculation.

### 2.1 Source Code

The following is the function selected for analysis:

``` python
@app.route("/login", methods=["GET", "POST"])
def login():

    if "user_id" in session:
        return redirect(url_for("students"))

    if request.method == "POST":

        email = request.form["email"].strip()
        password = request.form["password"]

        conn = mysql.get_db()
        cur = conn.cursor()

        cur.execute(
            "SELECT * FROM users WHERE email = %s",
            (email,)
        )

        user = cur.fetchone()

        if not user:
            flash("Invalid email or password.", "danger")
            cur.close()
            return redirect(url_for("login"))

        if not check_password_hash(user["password"], password):
            flash("Invalid email or password.", "danger")
            cur.close()
            return redirect(url_for("login"))

        session["user_id"] = user["id"]
        session["username"] = user["username"]

        cur.close()

        flash("Login successful!", "success")

        return redirect(url_for("students"))

    return render_template("login.html")
```

## 3. Identification of Decision Points

A decision point is a condition in the program that can lead to
different execution paths. The selected `login()` function contains four
decision points.

  -------------------------------------------------------------------------------------------------------
  Decision                Condition                                               Possible Outcomes
  ----------------------- ------------------------------------------------------- -----------------------
  D1                      `"user_id" in session`                                  True / False

  D2                      `request.method == "POST"`                              True / False

  D3                      `not user`                                              True / False

  D4                      `not check_password_hash(user["password"], password)`   True / False
  -------------------------------------------------------------------------------------------------------

**Total decision points (D) = 4**

## 4. Cyclomatic Complexity

Cyclomatic Complexity measures the number of linearly independent paths
through a program. For a single connected function, it can be calculated
using the decision-point formula:

\[ V(G) = D + 1 \]

Where: - (V(G)) = Cyclomatic Complexity - (D) = Number of decision
points

Substituting the value:

\[ V(G) = 4 + 1 = 5 \]

**Cyclomatic Complexity = 5**

Therefore, five linearly independent paths are identified for the basic
path-coverage analysis of this function.

## 5. Control Flow Graph (CFG)

A Control Flow Graph represents the flow of execution through a
function. Each decision creates alternative branches, and the branches
eventually lead to an outcome such as displaying the login page or
redirecting the user.

The CFG for the selected `login()` function is included below.

![Control Flow Graph for login function](WhiteBox_CFG_login.png)

{ALREADY PUSHED ON GITHUB} Control Flow Graph (CFG) of the `login()` function.

## 6. Independent Execution Paths

Based on the function's control flow, the following five independent
execution scenarios were selected.

  -----------------------------------------------------------------------
  Path                    Execution Scenario      Expected Result
  ----------------------- ----------------------- -----------------------
  P1                      User is already logged  Redirect to `/students`
                          in                      

  P2                      User is not logged in   Display the login page
                          and sends a GET request 

  P3                      POST request contains   Show invalid
                          an email that does not  credentials message and
                          exist                   redirect to `/login`

  P4                      User exists, but the    Show invalid
                          submitted password is   credentials message and
                          incorrect               redirect to `/login`

  P5                      User exists and the     Set the session, show
                          submitted password is   login success message,
                          correct                 and redirect to
                                                  `/students`
  -----------------------------------------------------------------------

## 7. White-Box Test Case Design

Five test cases were designed to cover the five independent execution
paths. The database operations were mocked during these tests so that
the internal login logic could be tested in isolation without depending
on a live database.

  -----------------------------------------------------------------------
  Test ID           Path              Test Input /      Expected Result
                                      Condition         
  ----------------- ----------------- ----------------- -----------------
  WB-01             P1                User already      Redirect to
                                      logged in         `/students`

  WB-02             P2                User not logged   Login page is
                                      in; GET request   displayed

  WB-03             P3                POST request with Invalid
                                      an unregistered   credentials
                                      email             message; redirect
                                                        to `/login`

  WB-04             P4                Registered email  Invalid
                                      with an incorrect credentials
                                      password          message; redirect
                                                        to `/login`

  WB-05             P5                Registered email  Login session is
                                      with the correct  created; redirect
                                      password          to `/students`
  -----------------------------------------------------------------------

## 8. Test Execution and Results

The test cases were executed using **Pytest 9.2.0**. The test file is
`tests/test_whitebox.py`.

  -----------------------------------------------------------------------
  Test ID           Scenario          Actual Result     Status
  ----------------- ----------------- ----------------- -----------------
  WB-01             Already logged-in Redirected to     PASS
                    user              students          

  WB-02             GET login page    Login page        PASS
                                      displayed         

  WB-03             Unregistered      Redirected to     PASS
                    email             login             

  WB-04             Incorrect         Redirected to     PASS
                    password          login             

  WB-05             Correct           Login successful; PASS
                    credentials       redirected to     
                                      students          
  -----------------------------------------------------------------------

### 8.1 Execution Summary

  Metric               Result
  ------------------ --------
  Total test cases          5
  Passed                    5
  Failed                    0
  Pass percentage        100%

All five white-box test cases passed successfully.

## 9. Test Evidence

The following evidence should be included with the submission:

1.  **CFG diagram:** `tests/WhiteBox_CFG_login.png`
2.  **Pytest execution screenshot:** A screenshot showing all five
    white-box tests passing.
3.  **Test source file:** `tests/test_whitebox.py`

The execution screenshot should be placed in the project folder and its
filename added here if required by the submission format.

## 10. Conclusion

White-box testing was successfully performed on the `login()` function
of the Student Management System. Four decision points were identified,
resulting in a cyclomatic complexity of 5. Five independent execution
paths were then selected and tested.

All five test cases passed, giving a 100% pass rate. The CFG and test
results provide evidence that the selected decision branches and login
scenarios were exercised. Since database operations were mocked, these
results specifically demonstrate the behavior of the login function's
logic under the tested conditions; they do not represent a separate
end-to-end test of the live database.

------------------------------------------------------------------------

**End of Report**
