
-- =====================================================
-- HR ANALYTICS PROJECT
-- SQL BUSINESS ANALYSIS
-- =====================================================

USE hr_analytics;


-- QUERY 1: OVERALL EMPLOYEE ATTRITION

SELECT
    COUNT(*) AS total_employees,

    SUM(CASE
        WHEN attrition = 'Yes' THEN 1
        ELSE 0
    END) AS employees_left,

    SUM(CASE
        WHEN attrition = 'No' THEN 1
        ELSE 0
    END) AS employees_stayed,

    ROUND(
        SUM(CASE WHEN attrition = 'Yes' THEN 1 ELSE 0 END)
        * 100.0 / COUNT(*),
        2
    ) AS attrition_rate

FROM employees;


-- QUERY 2: DEPARTMENT-WISE ATTRITION

SELECT
    department,
    COUNT(*) AS total_employees,

    SUM(
        CASE WHEN attrition = 'Yes' THEN 1 ELSE 0 END
    ) AS employees_left,

    ROUND(
        SUM(CASE WHEN attrition = 'Yes' THEN 1 ELSE 0 END)
        * 100.0 / COUNT(*),
        2
    ) AS attrition_rate

FROM employees

GROUP BY department

ORDER BY attrition_rate DESC;



-- QUERY 3: OVERTIME VS EMPLOYEE ATTRITION

SELECT
    overtime,

    COUNT(*) AS total_employees,

    SUM(
        CASE WHEN attrition = 'Yes' THEN 1 ELSE 0 END
    ) AS employees_left,

    SUM(
        CASE WHEN attrition = 'No' THEN 1 ELSE 0 END
    ) AS employees_stayed,

    ROUND(
        SUM(CASE WHEN attrition = 'Yes' THEN 1 ELSE 0 END)
        * 100.0 / COUNT(*),
        2
    ) AS attrition_rate

FROM employees

GROUP BY overtime

ORDER BY attrition_rate DESC;



-- QUERY 4: JOB ROLE-WISE ATTRITION

SELECT
    job_role,

    COUNT(*) AS total_employees,

    SUM(
        CASE WHEN attrition = 'Yes' THEN 1 ELSE 0 END
    ) AS employees_left,

    ROUND(
        SUM(CASE WHEN attrition = 'Yes' THEN 1 ELSE 0 END)
        * 100.0 / COUNT(*),
        2
    ) AS attrition_rate

FROM employees

GROUP BY job_role

ORDER BY attrition_rate DESC;



-- QUERY 5: SALARY ANALYSIS VS ATTRITION

SELECT
    attrition,

    COUNT(*) AS employee_count,

    ROUND(AVG(monthly_income), 2) AS average_salary,

    ROUND(
        MIN(monthly_income), 2
    ) AS minimum_salary,

    ROUND(
        MAX(monthly_income), 2
    ) AS maximum_salary

FROM employees

GROUP BY attrition

ORDER BY attrition;



-- QUERY 6: AGE GROUP-WISE ATTRITION

SELECT
    CASE
        WHEN age BETWEEN 18 AND 25 THEN '18-25'
        WHEN age BETWEEN 26 AND 35 THEN '26-35'
        WHEN age BETWEEN 36 AND 45 THEN '36-45'
        WHEN age BETWEEN 46 AND 55 THEN '46-55'
        WHEN age BETWEEN 56 AND 65 THEN '56-65'
        ELSE 'Other'
    END AS age_group,

    COUNT(*) AS total_employees,

    SUM(
        CASE WHEN attrition = 'Yes' THEN 1 ELSE 0 END
    ) AS employees_left,

    ROUND(
        SUM(CASE WHEN attrition = 'Yes' THEN 1 ELSE 0 END)
        * 100.0 / COUNT(*),
        2
    ) AS attrition_rate

FROM employees

GROUP BY age_group

ORDER BY
    MIN(age);




-- QUERY 7: JOB SATISFACTION VS ATTRITION

SELECT
    job_satisfaction,

    COUNT(*) AS total_employees,

    SUM(
        CASE WHEN attrition = 'Yes' THEN 1 ELSE 0 END
    ) AS employees_left,

    ROUND(
        SUM(CASE WHEN attrition = 'Yes' THEN 1 ELSE 0 END)
        * 100.0 / COUNT(*),
        2
    ) AS attrition_rate

FROM employees

GROUP BY job_satisfaction

ORDER BY job_satisfaction;



-- QUERY 8: WORK-LIFE BALANCE VS ATTRITION

SELECT
    work_life_balance,

    COUNT(*) AS total_employees,

    SUM(
        CASE WHEN attrition = 'Yes' THEN 1 ELSE 0 END
    ) AS employees_left,

    ROUND(
        SUM(CASE WHEN attrition = 'Yes' THEN 1 ELSE 0 END)
        * 100.0 / COUNT(*),
        2
    ) AS attrition_rate

FROM employees

GROUP BY work_life_balance

ORDER BY work_life_balance;
