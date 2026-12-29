
CREATE DATABASE IF NOT EXISTS hr_analytics;

USE hr_analytics;

CREATE TABLE IF NOT EXISTS employees (
    age INT,
    attrition VARCHAR(5),
    business_travel VARCHAR(30),
    daily_rate INT,
    department VARCHAR(50),
    distance_from_home INT,
    education INT,
    education_field VARCHAR(50),
    employee_number INT PRIMARY KEY,
    environment_satisfaction INT,
    gender VARCHAR(15),
    hourly_rate INT,
    job_involvement INT,
    job_level INT,
    job_role VARCHAR(60),
    job_satisfaction INT,
    marital_status VARCHAR(20),
    monthly_income INT,
    monthly_rate INT,
    num_companies_worked INT,
    overtime VARCHAR(5),
    percent_salary_hike INT,
    performance_rating INT,
    relationship_satisfaction INT,
    stock_option_level INT,
    total_working_years INT,
    training_times_last_year INT,
    work_life_balance INT,
    years_at_company INT,
    years_in_current_role INT,
    years_since_last_promotion INT,
    years_with_curr_manager INT
);
