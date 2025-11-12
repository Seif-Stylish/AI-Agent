<?php

namespace App\Http\Controllers;

use Illuminate\Http\Request;

class Chatbot extends Controller
{
    public function chatbot()
    {
        return view("chatbot");
    }
}
