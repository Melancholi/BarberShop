# dw-420W24Sec2-prj-grp2-Nelson



## Getting started

Setup the database:
1. first thing to do is to copy and paste the database.sql file and paste it to Oracle. Create all necessary tables before doing anything.

A few pre-generated accounts

-- >>> gen_pw('11') super admin, admin super / admin appoint
-- $2b$12$gqsQ8F1vZRxuRj.k2PM57eL/NA.Y/b6FxJ0SfihztJdlcPw7q2E9G'
-- >>> gen_pw('12') client or professional
-- '$2b$12$X6WVyVmfu98fH7KxjDYSCuPCqAnJa/o.RHaPxZi6Ojgq0u4ZXo6Vm'
-- >>> gen_pw('13') 
-- '$2b$12$q69QDA9zTxE3z1alMe4Nzuk2i6h4RP6TFkhriRm1vjwurnMApdg9i'

super admin
username = nasr
password = 11

admin appoint
username = badr
password = 11

admin user
username = Olive
password = 11

client 
username = client1
password = 12

professional
username = employee1
password = 12

----------- Clients (customers) ---------------------------  
INSERT INTO SALON_USER ( user_type ,access_level , user_name   ,email ,  password, phone_number, address, age )
      VALUES ('client',1,'client1','client1@email.com',  '$2b$12$X6WVyVmfu98fH7KxjDYSCuPCqAnJa/o.RHaPxZi6Ojgq0u4ZXo6Vm', '514-1234567', 'laval',22 ); 
INSERT INTO SALON_USER ( user_type ,access_level , user_name   ,email ,  password, phone_number, address, age )
  VALUES ('client',1,'client2','client2@email.com',  '$2b$12$X6WVyVmfu98fH7KxjDYSCuPCqAnJa/o.RHaPxZi6Ojgq0u4ZXo6Vm', '514-1234567', 'laval',23 ); 
  INSERT INTO SALON_USER ( user_type ,access_level , user_name   ,email ,  password, phone_number, address, age )
      VALUES ('client',1,'client3','client3@email.com',  '$2b$12$X6WVyVmfu98fH7KxjDYSCuPCqAnJa/o.RHaPxZi6Ojgq0u4ZXo6Vm', '514-1234567', 'laval',22 ); 
INSERT INTO SALON_USER ( user_type ,access_level , user_name   ,email ,  password, phone_number, address, age )
  VALUES ('client',1,'client4','client4@email.com',  '$2b$12$X6WVyVmfu98fH7KxjDYSCuPCqemployeeAnJa/o.RHaPxZi6Ojgq0u4ZXo6Vm', '514-1234567', 'laval',23 ); 
----------- client eng --------------------------- 
INSERT INTO SALON_USER ( user_type ,access_level , user_name   ,email ,  password, phone_number, address, age )
  VALUES ( 'client',1,'client10eng','client10eng@email.com',  '$2b$12$X6WVyVmfu98fH7KxjDYSCuPCqAnJa/o.RHaPxZi6Ojgq0u4ZXo6Vm', '514-4567890', 'Montreal', 24  ); 
----------- Phy clients ---------------------------  [8]
INSERT INTO SALON_USER ( user_type ,access_level , user_name   ,email ,  password, phone_number, address, age )
  VALUES ( 'client',1,'client1phy','client1phy@email.com',  '$2b$12$X6WVyVmfu98fH7KxjDYSCuPCqAnJa/o.RHaPxZi6Ojgq0u4ZXo6Vm', 'phy', 'Sce', 2022 ); 
----------  employees (professionals) ------------------------------- [9 11, 12 13, 14 15]
INSERT INTO SALON_USER ( user_type ,access_level , user_name   ,email ,  password, phone_number, address, age )
  VALUES ('professional',1,'employee1','employee1@email.com',  '$2b$12$X6WVyVmfu98fH7KxjDYSCuPCqAnJa/o.RHaPxZi6Ojgq0u4ZXo6Vm', '514-1234567', 'laval',22 ); 
INSERT INTO SALON_USER ( user_type ,access_level , user_name   ,email ,  password, phone_number, address, age )
  VALUES ('professional',1,'employee2','employee1@email.com',  '$2b$12$X6WVyVmfu98fH7KxjDYSCuPCqAnJa/o.RHaPxZi6Ojgq0u4ZXo6Vm', '514-1234567', 'laval',22 ); 
INSERT INTO SALON_USER ( user_type ,access_level , user_name   ,email ,  password, phone_number, address, age )
  VALUES ('professional',1,'employee3','employee1@email.com',  '$2b$12$X6WVyVmfu98fH7KxjDYSCuPCqAnJa/o.RHaPxZi6Ojgq0u4ZXo6Vm', '514-1234567', 'laval',22 ); 
--------------------------------------------
INSERT INTO SALON_USER ( user_type ,access_level , user_name   ,email ,  password, phone_number, address, age )
  VALUES ('professional',1,'employee4','employee1@email.com',  '$2b$12$X6WVyVmfu98fH7KxjDYSCuPCqAnJa/o.RHaPxZi6Ojgq0u4ZXo6Vm', '514-4567890', 'Montreal', 24  ); 
INSERT INTO SALON_USER ( user_type ,access_level , user_name   ,email ,  password, phone_number, address, age )
  VALUES ('professional',1,'employee5','employee1@email.com',  '$2b$12$X6WVyVmfu98fH7KxjDYSCuPCqAnJa/o.RHaPxZi6Ojgq0u4ZXo6Vm', '514-4567890', 'Montreal', 24  ); 
--------------------------------------------
INSERT INTO SALON_USER ( user_type ,access_level , user_name   ,email ,  password, phone_number, address, age )
  VALUES ('professional',1,'employee6','employee1@email.com',  '$2b$12$X6WVyVmfu98fH7KxjDYSCuPCqAnJa/o.RHaPxZi6Ojgq0u4ZXo6Vm', '438-12345678', 'ottawa', 28 ); 
INSERT INTO SALON_USER ( user_type ,access_level , user_name   ,email ,  password, phone_number, address, age )
  VALUES ('professional',1,'employee7','employee1@email.com',  '$2b$12$X6WVyVmfu98fH7KxjDYSCuPCqAnJa/o.RHaPxZi6Ojgq0u4ZXo6Vm', '438-12345678', 'ottawa', 28 );


Running the program
1. run the program using "py run.py" command

Explanation of the ui as a guest
1. first, you will be prmpted to the home page. As a guest. You will have access to home, list Appointments, about, API, Register and login
2. Home just prompts you to the homepage
3. list appointments shows you a list of Appointments with the option to filter by status and sort by. 
4. about just shows you all the Coder behind the website and a short description of the barbber websute.
5. API shows the documentation for view all appointments, add, udate and delete.
6. register lets you create an account either a client or a professional. Data validation is there to ensure that nothing breaks.
7. login lets the user, login if they already have an account

Explanation of the ui as a client
1. list appointment now lets the user to add a report and update the appointment
2. the add appointment tab lets the user add an appointment
3. my appointments lets the user looks at their appointments as well as the option to add a report and update The user can add as many reports as they want.
4. my reports lets the user look at all of their reports
5. edit profile lets the user to edit its own profile, incliding the option to delete its account
6. logout button lets the user logout 

Explanation of the ui as a professional
1. list appointment now lets the professional reply to report and update
2. the add appointment tab lets the professional add an appointment
3. my appointments lets the professional look at their appointments as well as the option to reply a report.
4. my reports lets the professional look at all of their reports
5. edit profile lets the professional to edit its own profile, incliding the option to delete its account
6. logout button lets the professional logout 






admin appoint ui functions
1. in list appointments it lets the admin to show details, add a report, update, delete and edit the report from there. there is also a sort and status filter
2. in Admin Panel it does the same thing as list appointments, but adds the function to add an appointment. 

admin user ui functions
1. inside the admin panel it lets the admin register.
2. it also lists all the users with the option to either delete user, warn user, block user and edit profile.
3. there is also a filter to filter the users.

super admin ui functions 
1. in the admin panel, it lets the super admin choose between user admin panel, appointment admin panel and view all logs. 
2. user Admin panel is the same function as user admin panel and same for appointment admin panel.
3. view all logs shows all the logs of all admins