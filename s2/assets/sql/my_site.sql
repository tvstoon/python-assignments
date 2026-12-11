create table users (
    firs_name varchar(100),
    last_name varchar(150),
    age integer,
    bio varchar(500)
);

drop TABLE users;

insert into users VALUES ('nastaran','hoseini',20,'good man'),('maryam','mirzaei',78,'good wiman'),('saber','jafari',38,'good man');

select * from users;

select * from users where firs_name = 'matyam';

delete from users;

delete from users where last_name='jafari';