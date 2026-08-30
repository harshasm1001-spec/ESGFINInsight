import { useEffect, useState } from "react";


import DashboardLayout from "../../layouts/DashboardLayout";

import ChartCard from "../../components/ChartCard";

import DataTable from "../../components/DataTable";


import {

    getProcessingQueue

} from "../../services/adminService";







function ProcessingQueue(){



const [queue,setQueue]=useState([]);

const [loading,setLoading]=useState(true);

const [error,setError]=useState("");








useEffect(()=>{


loadQueue();


},[]);









const loadQueue = async()=>{


try{


const data = await getProcessingQueue();


setQueue(data || []);



}

catch(err){


console.log(err);


setError(
"Unable to load processing queue"
);


}

finally{


setLoading(false);


}


};









if(loading){


return(

<DashboardLayout>


<h2>

Loading processing queue...

</h2>


</DashboardLayout>


);


}









return(


<DashboardLayout>





<h1>

Processing Queue

</h1>



<p>

Monitor document processing and assessment workflow

</p>









{
error &&

<p className="error">

{error}

</p>

}









<ChartCard title="Processing Status">







<DataTable



columns={[



{
label:"Queue Code",

key:"queue_code"

},




{
label:"Document ID",

key:"document_id"

},




{
label:"Status",

key:"status"

},




{
label:"Created Date",

key:"created_at"

},




{
label:"Started Date",

key:"started_at"

},




{
label:"Completed Date",

key:"completed_at"

},




{
label:"Remarks",

key:"remarks"

}



]}



data={queue}


/>







</ChartCard>









</DashboardLayout>


);


}



export default ProcessingQueue;