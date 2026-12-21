export const books = [
 {id:'wuthering', title:'Грозовой перевал', author:'Эмили Бронте', year:1956, price:4500, condition:'Хорошее', category:'Зарубежная классика', description:'История страсти, одиночества и разрушительной любви среди суровых вересковых пустошей Йоркшира.'},
 {id:'wolf', title:'Степной волк', author:'Герман Гессе', year:1977, price:3900, condition:'Очень хорошее', category:'Философская проза', description:'Роман о поиске себя, внутренней раздвоенности и попытке обрести свободу от собственных противоречий.'},
 {id:'jane', title:'Джейн Эйр', author:'Шарлотта Бронте', year:1955, price:5200, condition:'Хорошее', category:'Зарубежная классика', description:'История независимой молодой женщины, её взросления, испытаний и любви.'},
 {id:'laughing', title:'Человек, который смеётся', author:'Виктор Гюго', year:1953, price:6900, condition:'Очень хорошее', category:'Зарубежная классика', description:'Роман о человеческом достоинстве, любви и противоречиях общества, рассказанный через судьбу Гуинплена.'}
];
// Additional editions use the same illustrative photographs of their corresponding titles.
books.push(...books.slice().map((book,i)=>({...book,id:book.id+'-archive',imageId:book.id,year:book.year-5,price:book.price+800+i*100,condition:'Хорошее'})));
export const categories=['Все книги','Зарубежная классика','Философская проза'];
