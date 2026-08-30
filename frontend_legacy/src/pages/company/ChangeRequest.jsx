import { useEffect, useState } from "react";


import DashboardLayout from "../../layouts/DashboardLayout";


import ChartCard from "../../components/ChartCard";


import {

createChangeRequest,

getChangeRequests

} from "../../services/companyService";







function ChangeRequest(){



const companyId = 1; 
// Later replace with logged-in company id



const [reason,setReason]=useState("");

const [requests,setRequests]=useState([]);


const [message,setMessage]=useState("");

const [loading,setLoading]=useState(false);









useEffect(()=>{


loadRequests();


},[]);









const loadRequests = async()=>{


try{


const data = await getChangeRequests(

companyId

);



setRequests(data || []);



}

catch(error){


console.log(error);


}



};









const submitRequest = async()=>{


if(!reason){


setMessage(

"Please enter request reason"

);


return;


}




try{


setLoading(true);



await createChangeRequest({


company_id:companyId,


reason:reason



});





setMessage(

"Change request submitted successfully"

);



setReason("");



loadRequests();



}

catch(error){


console.log(error);



setMessage(

"Unable to submit request"

);


}

finally{


setLoading(false);


}



};









return(


<DashboardLayout>





<h1>

Change Requests

</h1>



<p>

Request correction or review of assessment results

</p>









<ChartCard title="Create Request">





<label>

Reason for Change

</label>




<textarea


rows="5"


placeholder="Explain required correction"


value={reason}


onChange={(e)=>

setReason(e.target.value)

}


/>







<button


className="primary-btn"


onClick={submitRequest}


disabled={loading}


>


{

loading

?

"Submitting..."

:

"Submit Request"

}



</button>







{

message &&

<p>

{message}

</p>

}



</ChartCard>









<ChartCard title="Request History">





<table className="data-table">


<thead>


<tr>


<th>

Request

</th>


<th>

Status

</th>


<th>

Remarks

</th>


</tr>


</thead>







<tbody>



{

requests.length > 0

?


requests.map(

(item,index)=>(


<tr key={index}>


<td>

{

item.reason ||

item.request_type

}

</td>



<td>

{

item.status ||

"Pending"

}

</td>



<td>

{

item.remarks ||

"-"

}

</td>



</tr>


)


)

:

<tr>


<td colSpan="3">

No requests submitted

</td>


</tr>



}



</tbody>


</table>







</ChartCard>








</DashboardLayout>


);


}



export default ChangeRequest;