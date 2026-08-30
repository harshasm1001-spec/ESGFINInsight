import { useEffect, useState } from "react";

import DashboardLayout from "../../layouts/DashboardLayout";

import ChartCard from "../../components/ChartCard";

import {
    getCompanies
} from "../../services/adminService";

import api from "../../services/api";




function DocumentUpload(){


const [companies,setCompanies]=useState([]);

const [companyId,setCompanyId]=useState("");

const [documentType,setDocumentType]=useState("");

const [file,setFile]=useState(null);

const [message,setMessage]=useState("");

const [loading,setLoading]=useState(false);





useEffect(()=>{

    loadCompanies();

},[]);







const loadCompanies = async()=>{


try{


const data = await getCompanies();


setCompanies(data || []);



}
catch(error){

console.log(error);

setMessage(
"Unable to load companies"
);

}



};








const uploadDocument = async()=>{


if(
!companyId ||
!documentType ||
!file
){


setMessage(
"Please select company, document type and file"
);


return;


}




try{


setLoading(true);


setMessage("");



const formData = new FormData();



// Backend fields

formData.append(
"company_id",
Number(companyId)
);



formData.append(
"document_type",
documentType
);



// FIXED USER ID
// Admin user id from database

formData.append(
"uploaded_by",
1
);



formData.append(
"file",
file
);








const response = await api.post(

"/documents/upload",

formData,

{
    headers:{
        "Content-Type":"multipart/form-data"
    }
}

);







console.log(
"UPLOAD RESPONSE",
response.data
);



setMessage(
"Document uploaded successfully"
);



setFile(null);



}

catch(error){


console.log(
"UPLOAD ERROR",
error.response?.data || error
);



let errorMessage = "Upload failed";



if(error.response?.data?.detail){


    if(
        typeof error.response.data.detail === "string"
    ){

        errorMessage = error.response.data.detail;


    }
    else{


        errorMessage = JSON.stringify(
            error.response.data.detail
        );


    }

}



setMessage(errorMessage);



}

finally{


setLoading(false);


}



};









return(


<DashboardLayout>



<h1>

Upload Documents

</h1>



<p>

Upload BRSR and Financial documents for ESGFIN assessment

</p>









<ChartCard title="Document Upload">







<div className="form-group">


<label>

Select Company

</label>



<select


value={companyId}


onChange={(e)=>

setCompanyId(e.target.value)

}


>



<option value="">

Select Company

</option>




{

companies.map(

(company)=>(


<option

key={company.id}

value={company.id}

>


{company.company_name}


</option>


)


)

}



</select>



</div>









<div className="form-group">


<label>

Document Type

</label>



<select


value={documentType}


onChange={(e)=>

setDocumentType(e.target.value)

}


>



<option value="">

Select Type

</option>



<option value="BRSR">

BRSR Report (PDF)

</option>



<option value="BALANCE_SHEET">

Balance Sheet (Excel)

</option>



<option value="INCOME_STATEMENT">

Income Statement (Excel)

</option>



</select>


</div>









<div className="form-group">


<label>

Choose File

</label>



<input


type="file"


onChange={(e)=>

setFile(e.target.files[0])

}


/>


</div>









<button


className="primary-btn"


onClick={uploadDocument}


disabled={loading}


>


{

loading

?

"Uploading..."

:

"Upload Document"

}



</button>









{

message &&

<p>

{message}

</p>

}







</ChartCard>







</DashboardLayout>


);


}



export default DocumentUpload;