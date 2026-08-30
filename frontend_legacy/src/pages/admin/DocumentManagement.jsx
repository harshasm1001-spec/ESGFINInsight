import { useEffect, useState } from "react";


import DashboardLayout from "../../layouts/DashboardLayout";

import ChartCard from "../../components/ChartCard";

import DataTable from "../../components/DataTable";


import {
    getDocuments
} from "../../services/adminService";






function DocumentManagement(){



const [documents,setDocuments]=useState([]);

const [loading,setLoading]=useState(true);

const [error,setError]=useState("");








useEffect(()=>{


loadDocuments();


},[]);









const loadDocuments = async()=>{


try{


const data = await getDocuments();


setDocuments(data || []);



}

catch(err){


console.log(err);


setError(
"Unable to load documents"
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

Loading documents...

</h2>

</DashboardLayout>

);


}









return(


<DashboardLayout>





<h1>

Document Management

</h1>



<p>

Manage uploaded BRSR and financial documents

</p>









{
error &&

<p className="error">

{error}

</p>

}









<ChartCard title="Uploaded Documents">







<DataTable



columns={[



{
label:"Document Code",

key:"document_code"

},



{
label:"Document Name",

key:"original_filename"

},



{
label:"Document Type",

key:"document_type"

},



{
label:"Upload Date",

key:"upload_date"

},



{
label:"Status",

key:"is_active"

}



]}



data={documents}



/>








</ChartCard>









</DashboardLayout>


);


}





export default DocumentManagement;