function DataTable({

    columns,

    data=[]

}){





return(


<div className="table-container">





<table className="data-table">





<thead>


<tr>


{

columns.map(

(column,index)=>(


<th key={index}>

{column.label}

</th>


)


)

}


</tr>


</thead>









<tbody>





{

data.length > 0 ?


data.map(

(row,rowIndex)=>(


<tr key={rowIndex}>


{


columns.map(

(column,colIndex)=>(


<td key={colIndex}>


{


row[column.key] !== null &&

row[column.key] !== undefined

?

String(row[column.key])


:

"-"


}



</td>


)


)


}




</tr>


)


)

:



<tr>


<td

colSpan={columns.length}

className="empty-data"

>


No data available


</td>


</tr>



}





</tbody>






</table>







</div>


);


}



export default DataTable;