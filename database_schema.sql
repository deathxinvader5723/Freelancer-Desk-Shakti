CREATE DATABASE freelancer_desk_db001;
use freelancer_desk_db001;



CREATE TABLE clients(
client_id int AUTO_INCREMENT PRIMARY KEY,
client_name varchar(50) NOT NULL,
client_desc varchar(100),
company varchar(50),
email varchar(256) UNIQUE,
phone varchar(20)
);





CREATE TABLE projects(
project_id int AUTO_INCREMENT PRIMARY KEY,
project_name varchar(100) NOT NULL,
project_desc varchar (500),
client_id int NOT NULL,
project_status varchar(20) NOT NULL 
	DEFAULT 'Pending' 
	CHECK (project_status IN (
        'Pending',
        'In Progress',
        'Completed',
        'On Hold',
        'Cancelled'
    )),
project_startdate date,
project_deadline  date,
project_budget decimal(10,2) NOT NULL DEFAULT 0.00 CHECK (project_budget>=0) ,

FOREIGN KEY (client_id)
REFERENCES clients(client_id)
 );
 DESC projects;
 
 
 
 
 CREATE TABLE payments(
 payment_id int PRIMARY KEY AUTO_INCREMENT,
 project_id int NOT NULL,
 payment_date date NOT NULL,
 amount decimal(10,2) NOT NULL CHECK (amount>0),
 payment_desc varchar(100),
 
 FOREIGN KEY (project_id)
 REFERENCES projects(project_id)
 );
 DESC payments;
 
 
 
 
 CREATE TABLE skills(
 skill_id int PRIMARY KEY AUTO_INCREMENT,
 skill_name varchar(50) NOT NULL UNIQUE,
 skill_desc varchar(100)
 );
 DESC skills;
 
 
 
 
 CREATE TABLE projects_skills(
 skill_id int NOT NULL,
 project_id int NOT NULL,
 
 PRIMARY KEY(skill_id, project_id),
 
 FOREIGN KEY(skill_id)
 REFERENCES skills(skill_id)
 ON DELETE CASCADE,
 
 FOREIGN KEY(project_id)
 REFERENCES projects(project_id)
 ON DELETE CASCADE
);


DESC projects_skills;
