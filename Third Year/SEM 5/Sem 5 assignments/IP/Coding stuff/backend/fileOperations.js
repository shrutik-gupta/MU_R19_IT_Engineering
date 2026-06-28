const app = require('express');
const fs = require('fs');

fs.writeFile('file.txt','Hello world', (err)=>{
  if(err){
    console.log(err);
  }
  else{
    console.log("File written successfully");
  }
})

fs.appendFile('file.txt', '\ni am appended', (err)=>{
  if(err){
    console.log(err)
  }
  else{
    console.log("appended")
  }
})

fs.rename('file.txt', 'newFile.txt', (err)=>{
  if(err){
    console.log(err)
  }
  else{
    console.log("Renamed")
  }
})

fs.readFile('file.txt', 'utf8', (err, data)=>{
  if(err){
    console.log(err)
  }
  else{
    console.log(data)
  }
})

fs.unlink('newFile.txt', (err)=>{
  if(err){
    console.log(err);
  }
  else{
    console.log("deleted file successfully")
  }
})
  